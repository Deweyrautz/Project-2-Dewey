import json
from pathlib import Path

import joblib
import matplotlib.pyplot as plt
import pandas as pd
import sklearn
import streamlit as st

HERE = Path(__file__).resolve().parent
MODEL = HERE / "model.joblib"
INFO = HERE / "model_info.json"


@st.cache_resource
def load_model(path, modified_ns):
    return joblib.load(path)


@st.cache_data
def load_info(path, modified_ns):
    return json.loads(path.read_text(encoding="utf-8"))


def evaluate(info):
    st.subheader("Held-out test results")
    table = pd.DataFrame(info["thresholds"]).sort_values("threshold")
    threshold = info["threshold"]
    chosen = table.loc[table["threshold"] == threshold].iloc[0]
    test_rows = int(chosen[["tn", "fp", "fn", "tp"]].sum())
    fraud_rows = int(chosen["tp"] + chosen["fn"])
    st.caption(f"{test_rows:,} transactions · {fraud_rows:,} observed fraud cases")

    left, right = st.columns(2)
    cost_fn = left.number_input(
        "Cost of a missed fraud ($)", min_value=0, value=info["cost_fn"]
    )
    cost_fp = right.number_input(
        "Cost of an unnecessary review ($)", min_value=0, value=info["cost_fp"]
    )
    table["cost"] = table["fn"] * cost_fn + table["fp"] * cost_fp
    baseline_cost = fraud_rows * cost_fn
    explored = st.select_slider(
        "Explore a threshold on the test set",
        options=table["threshold"].tolist(),
        value=threshold,
        format_func=lambda value: f"{value:.4g}",
    )
    st.caption(
        f"The deployed action uses the validation-selected threshold of {threshold:.4g}. "
        "The slider shows how test-set results change."
    )
    row = table.loc[table["threshold"] == explored].iloc[0]
    tn, fp, fn, tp = (int(row[key]) for key in ("tn", "fp", "fn", "tp"))
    precision = f"{tp / (tp + fp):.1%}" if tp + fp else "No alerts"
    recall = f"{tp / fraud_rows:.1%}" if fraud_rows else "No fraud cases"
    a, b, c, d = st.columns(4)
    a.metric("Estimated model cost", f"${row['cost']:,.0f}")
    b.metric("All-legitimate baseline cost", f"${baseline_cost:,.0f}")
    c.metric("Precision", precision)
    d.metric("Recall", recall)
    st.table(pd.DataFrame(
        {"Proceed": [tn, fn], "Flag for review": [fp, tp]},
        index=["Actual legitimate", "Actual fraud"],
    ))
    st.write(
        f"At this threshold, the model sends {tp + fp:,} transactions for review "
        f"and misses {fn:,} fraud cases. The all-legitimate baseline sends none "
        f"for review and misses {fraud_rows:,}."
    )

    fig, ax = plt.subplots(figsize=(8, 3), layout="constrained")
    ax.plot(table["threshold"], table["cost"], color="#0F8DA6", label="FraudGuard")
    ax.axhline(baseline_cost, color="#617581", linestyle=":", label="All legitimate")
    ax.axvline(explored, color="#AA6300", linestyle="--", label="Slider threshold")
    ax.set(xlabel="Fraud probability threshold", ylabel="Estimated test-set cost ($)")
    ax.legend()
    st.pyplot(fig)
    plt.close(fig)


def score_transaction(model, info, ranges):
    st.subheader("Score a transaction")
    with st.form("transaction"):
        inputs = {}
        columns = st.columns(3)
        for index, feature in enumerate(ranges.index):
            bounds = ranges.loc[feature]
            label = {"Time": "Time (seconds)", "Amount": "Transaction amount"}.get(
                feature, feature
            )
            inputs[feature] = columns[index % len(columns)].number_input(
                label,
                min_value=float(bounds["Minimum"]),
                max_value=float(bounds["Maximum"]),
                value=float(bounds["Example"]),
                format="%.8g",
            )
        submitted = st.form_submit_button("Score transaction", type="primary")

    if submitted:
        row = pd.DataFrame([inputs], columns=ranges.index.tolist())
        fraud_index = list(model.classes_).index(1)
        probability = float(model.predict_proba(row)[0, fraud_index])
        threshold = info["threshold"]
        st.metric("Estimated fraud probability", f"{probability:.4%}")
        if probability >= threshold:
            st.warning("Flag for additional review.")
        else:
            st.success("Proceed through normal processing.")
        st.caption(f"Transactions at or above {threshold:.4%} are flagged.")


st.set_page_config(page_title="FraudGuard", layout="wide")
st.title("FraudGuard")
st.write(
    "Fraud-prevention analysts can estimate the risk of an individual credit card "
    "transaction and decide whether to flag it for additional review."
)

missing = [path.name for path in (MODEL, INFO) if not path.is_file()]
if missing:
    st.info("Connect the FraudGuard training outputs to enable scoring and evaluation.")
    st.code("\n".join(missing), language=None)
    st.caption("Place these files beside app.py. See README.md for the training export format.")
    st.stop()

info = load_info(INFO, INFO.stat().st_mtime_ns)
if sklearn.__version__ != info["sklearn_version"]:
    st.error(
        f"The model was trained with scikit-learn {info['sklearn_version']}. "
        f"This app is running {sklearn.__version__}. Install the matching version."
    )
    st.stop()

model = load_model(MODEL, MODEL.stat().st_mtime_ns)
ranges = pd.DataFrame.from_dict(info["feature_ranges"], orient="index").rename(
    columns={"min": "Minimum", "max": "Maximum", "example": "Example"}
)
ranges = ranges.loc[info["features"]]
prediction, evaluation, limits = st.tabs(["Score a transaction", "Test results", "Limits"])
with prediction:
    score_transaction(model, info, ranges)
with evaluation:
    evaluate(info)
with limits:
    st.subheader("When to use caution")
    st.write(info["weakest_segment"])
    st.write(
        "The ULB dataset covers European cardholders over two days in September 2013. "
        "The original inputs behind the anonymized PCA components are confidential. "
        "Confirm that the same components are available before scoring new transactions. "
        "Use the result to support analyst review."
    )
    st.subheader("Training input ranges")
    st.dataframe(ranges[["Minimum", "Maximum"]])
