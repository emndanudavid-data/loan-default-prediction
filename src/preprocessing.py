# preprocessing.py

import pandas as pd


def encode_features(df):
    return pd.get_dummies(df, drop_first=True)


def split_features_target(df, target='Loan_Status_Y'):
    X = df.drop(target, axis=1)
    y = df[target]
    return X, y