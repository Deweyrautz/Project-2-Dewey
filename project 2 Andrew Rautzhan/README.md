# FraudGuard

FraudGuard is an MGIS 355 project by Andrew Rautzhan. It estimates the probability of fraud for an individual credit card transaction and helps fraud-prevention analysts decide whether to flag it for review.

[Project context and requirements](project_context.md)

## Run the Streamlit app

From the repository root, install the pinned dependencies and start the app with Python 3.12.

```bash
python -m pip install -r "project 2 Andrew Rautzhan/requirements.txt"
python -m streamlit run "project 2 Andrew Rautzhan/app.py"
```

## Connect the training outputs

Save `model.joblib` and `model_info.json` beside `app.py`. Use the scikit-learn version pinned in `requirements.txt`. The app shows a setup message until both files are present.

- `model.joblib` is the fitted classifier or preprocessing pipeline. It accepts a DataFrame in training feature order and exposes `predict_proba` and `classes_` with fraud labeled `1`.
- `model_info.json` contains `sklearn_version`, the ordered `features` list, and `feature_ranges`. Each feature has numeric `min`, `max`, and `example` values. Derive the bounds from training data and use one representative training row for the example values.
- Include the validation-selected `threshold`, the integer `cost_fn` and `cost_fp` in dollars, and a `weakest_segment` string that names the segment, metric, and measured value.
- Include a `thresholds` list with one row per distinct threshold, including the validation-selected value. Each row contains numeric `threshold` and integer `tn`, `fp`, `fn`, and `tp` from the same held-out test set using the rule `probability >= threshold`. The app uses this table to compare the classifier with the all-legitimate baseline.

For Streamlit Community Cloud, the entry point is `project 2 Andrew Rautzhan/app.py`. The deployed app and video links will be added when available.
