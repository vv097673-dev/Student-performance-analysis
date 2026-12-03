"""Data cleaning and preprocessing utilities."""

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler


def handle_missing_values(data: pd.DataFrame) -> pd.DataFrame:
    cleaned = data.copy()
    for column in cleaned.select_dtypes(include="number").columns:
        cleaned[column] = cleaned[column].fillna(cleaned[column].median())
    for column in cleaned.select_dtypes(exclude="number").columns:
        if cleaned[column].isna().any():
            cleaned[column] = cleaned[column].fillna(cleaned[column].mode().iloc[0])
    return cleaned


def numeric_summary(data: pd.DataFrame) -> pd.DataFrame:
    numeric = data.select_dtypes(include="number")
    if numeric.empty:
        return pd.DataFrame()
    summary = numeric.agg(["mean", "median", "std", "min", "max"]).T
    summary["mode"] = numeric.mode().iloc[0]
    return summary


def build_prediction_preprocessor(
    categorical_features: list[str],
    numerical_features: list[str],
) -> ColumnTransformer:
    return ColumnTransformer(
        transformers=[
            ("numeric", StandardScaler(), numerical_features),
            ("categorical", OneHotEncoder(handle_unknown="ignore"), categorical_features),
        ]
    )
