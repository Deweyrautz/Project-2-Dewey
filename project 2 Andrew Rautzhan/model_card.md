# FraudGuard model card

Fraud-prevention analysts score one credit card transaction at a time and flag it for additional review at or above a score of 0.193629889332123. The target is the dataset's observed `Class` label (1 for fraud, 0 for legitimate).

## Data and training

The source is the [ULB Credit Card Fraud Detection dataset on Kaggle](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud). The training copy was downloaded from Kaggle because the attachment exceeded the workspace transfer limit. It has 284,807 transactions and 492 observed frauds from two days in September 2013. The downloaded CSV has SHA-256 `76274b691b16a6c49d3f159c883398e03ccd6d1ee12d9d8ee38f4b4b98551a89`. The uploaded copy was unavailable for a hash comparison.

The inputs are Time, Amount, and V1–V28. Time and Amount are assumed available at scoring. V1–V28 are anonymized PCA components whose original variables are confidential. Their availability at scoring needs confirmation. Class is reserved for evaluation and supervised training labels.

The chronological split contains 170,882 training, 56,963 validation, and 56,962 test transactions. The cutoffs keep transactions recorded in the same second together. Exact duplicate rows were retained because there is no transaction identifier to verify whether they represent the same transaction. The random forest uses 100 trees, maximum depth 12, two samples per leaf, and seed 355.

## Decision and held-out results

Andrew chose the random forest after reviewing validation accuracy and the false-alert trade-off. At the minimum-cost validation thresholds, the random forest caught 44 of 57 frauds with 13 false alerts and an estimated cost of $2,730. Logistic regression caught 46 of 57 with 60 false alerts and cost $2,800. Both thresholds use the checkpoint's illustrative $200 per missed fraud and $10 per unnecessary review.

| Method | Fraud caught | Fraud missed | False alerts | Estimated cost |
| --- | ---: | ---: | ---: | ---: |
| All legitimate | 0 | 75 | 0 | $15,000 |
| Logistic regression | 60 | 15 | 69 | $3,690 |
| Random forest | 58 | 17 | 16 | $3,560 |

The random forest had 78.4% precision, 77.3% recall, and 78.4% average precision on the test set. Of two test segments split at the median training amount, transactions above 21.89 had lower recall (20 of 26 frauds caught, 76.9%). The small number of frauds limits the precision of this comparison.

Use the model to prioritize human review. Confirm PCA feature availability, measure performance on recent labeled transactions, and validate the cost assumptions before operational use. At the two fixed thresholds on this test set, logistic regression would have a lower estimated cost if a missed fraud cost more than $265 with the false-alert cost held at $10.
