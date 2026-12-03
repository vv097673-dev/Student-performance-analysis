import pandas as pd

from utils.preprocessing import handle_missing_values, numeric_summary


def test_missing_values_are_filled():
    data = pd.DataFrame({
        "Age": [18, None, 20],
        "Gender": ["Male", None, "Female"],
        "Exam_Score": [70, None, 90],
    })
    cleaned = handle_missing_values(data)
    assert not cleaned.isna().any().any()


def test_numeric_summary_contains_statistics():
    data = pd.DataFrame({"Exam_Score": [40, 60, 80]})
    summary = numeric_summary(data)
    assert {"mean", "median", "std", "min", "max"}.issubset(summary.columns)
