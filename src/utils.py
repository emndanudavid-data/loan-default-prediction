# utils.py

import pandas as pd


def convert_predictions_to_labels(predictions):
    return ['Y' if p == 1 else 'N' for p in predictions]


def create_submission(ids, predictions, filename="submission.csv"):
    submission = pd.DataFrame({
        'Loan_ID': ids,
        'Loan_Status': predictions
    })
    submission.to_csv(filename, index=False)
    return submission