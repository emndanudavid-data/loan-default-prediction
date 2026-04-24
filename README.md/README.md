# Loan Default Prediction

## Project Overview

This project builds a machine learning model to predict whether a loan application will be approved based on applicant financial and demographic data.

---

## Objective

To develop a predictive model that helps financial institutions assess loan applications and minimize default risk.

---

## Dataset

* Source: Kaggle Loan Prediction Dataset
* Rows: 614
* Features: 13
* Target Variable: `Loan_Status` (Approved / Not Approved)

---

## Data Preprocessing

* Handled missing values using:

  * Mode for categorical variables
  * Median for numerical variables
* Removed irrelevant features (`Loan_ID`)
* Applied one-hot encoding for categorical variables
* Scaled features for Logistic Regression

---

## Models Used

* Logistic Regression (baseline)
* Random Forest (ensemble model)

---

## Model Performance

| Model               | Accuracy |
| ------------------- | -------- |
| Logistic Regression | **86%**  |
| Random Forest       | 81%      |
| Tuned Random Forest | 85%      |

---

## Key Insights

* Applicant Income is the strongest predictor of loan approval
* Credit History plays a critical role in decision-making
* Demographic factors (gender, dependents) have minimal impact

---

## Final Model

Logistic Regression was selected due to:

* Best performance
* Simplicity
* Strong generalization on small dataset

---

## Evaluation Metrics

* Accuracy
* Precision / Recall / F1-score
* ROC-AUC Curve

---

## Kaggle Submission

A full pipeline was built to:

* Apply preprocessing to unseen test data
* Generate predictions
* Create submission file

---

## Tech Stack

* Python
* Pandas, NumPy
* Scikit-learn
* Matplotlib, Seaborn

---

## Project Structure

```
loan-default-prediction/
│── data/
│── notebooks/
│── src/
│── outputs/
│── README.md
```

---

## Conclusion

The project demonstrates how simple, interpretable models like Logistic Regression can outperform more complex models on structured financial datasets.

---

## Future Improvements

* Hyperparameter tuning
* Handling class imbalance
* Trying advanced models (XGBoost)
