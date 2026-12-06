# FraudGuard project context

## Andrew’s checkpoint plan

- Fraud-prevention analysts at financial institutions decide whether to flag an individual credit card transaction for additional review or let it proceed through normal processing. One row per individual credit card transaction.
- Predict the probability that the historical label `Class` is 1 (fraudulent). A value of 0 is legitimate. Use `Class` only as the target.
- Use the ULB Credit Card Fraud Detection dataset. The checkpoint reports 284,807 transactions from European cardholders over two days in September 2013, including 492 fraud cases (about 0.173%). Verify these counts from the downloaded data and verify the terms of use. [Dataset](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud)
- Candidate inputs are `Amount`, `Time` (seconds since the first recorded transaction), and anonymized PCA components `V1`–`V28`. The checkpoint treats Amount and Time as available when scoring. The availability of the confidential source variables behind the PCA components is an assumption to document and investigate.
- Use the earliest 60% for training, the next 20% for validation, and the last 20% for testing. Choose a threshold using validation and report held-out results. Compare an all-legitimate baseline with logistic regression and random forest using recall, precision, confusion matrices, and estimated costs.
- Start with illustrative costs of $200 per false negative and $10 per false positive. Evaluate alternatives and explain the chosen threshold in terms of investigation costs and missed fraud.

## Course requirements to track

- Real data must have at least 1,000 rows, at least five candidate features, an observed target, documented license or terms, and no direct personal identifiers. Document three actual data problems and how each was handled. Keep each data file under 100 MB and document sampling if needed.
- `model.ipynb` must reproduce the load, check, split, fit, and evaluate steps in order on a clean machine. Use a separate cell with a preceding explanation for each step. Fit the baseline first and compare the simple and more complex models. Save the trained artifact as `model.joblib`.
- `app.py` and `requirements.txt` support a deployed Streamlit Community Cloud app. Identify the analyst and decision on the first screen. Support scoring one transaction with a probability and recommended action. Show test results against baseline, a confusion matrix and costs, an interactive threshold trade-off, the weakest segment and training ranges, and at least one sentence computed from the data. Constrain inputs to the training ranges, handle undefined metrics, and load the saved model with `@st.cache_resource`.
- Write `model_card.md` with the decision, grain, target and exclusions, data, feature availability and deliberate exclusions, split, baseline, test performance, threshold and costs, quantified weakest segment, inappropriate uses, and what would change the recommendation. Write `data.md` with provenance, terms, dimensions, and the three data checks.
- In `verification.md`, independently recompute two numbers displayed in the app using the notebook and compare them with the displayed values. Refit without the most suspicious feature and interpret the change. Use `disclosure.md` to record what Andrew and the agent did, overrides, and one actual agent error.
- The assignment calls for a repository ZIP named `mgis355_p2_lastname_firstname`, plus repository, app, and video links on MyCourses. Confirm the exact deadline there. Andrew records the defense in his own voice and on camera, with the deployed URL visible, within three minutes. Cover the decision, one case from input to action, test results in business units, the threshold and weakest segment, one defended choice and one verification, and what would change the recommendation.

Sources supplied by Andrew are *Checkpoint 2 (2).pdf* for the planned design and *MGIS355_Project2 (3).pdf* for the assignment requirements.
