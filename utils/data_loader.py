"""Loading, validation, and upload helpers."""
from pathlib import Path
from typing import Iterable

import pandas as pd
import streamlit as st


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DATA_PATH = PROJECT_ROOT / "data" / "student_performance.csv"
REQUIRED_COLUMNS = [
    "Student_ID", "Age", "Gender", "Study_Hours_Per_Day",
    "Attendance_Percentage", "Assignment_Completion", "Previous_Scores",
    "Exam_Score", "Learning_Style", "Motivation_Level", "Stress_Level",
    "Internet_Access", "Parental_Education",
    "Extracurricular_Activities", "Technology_Usage_Hours",
]
NUMERIC_COLUMNS = [
    "Age", "Study_Hours_Per_Day", "Attendance_Percentage",
    "Assignment_Completion", "Previous_Scores", "Exam_Score",
    "Technology_Usage_Hours",
]
CATEGORICAL_COLUMNS = [
    "Gender", "Learning_Style", "Motivation_Level", "Stress_Level",
    "Internet_Access", "Parental_Education", "Extracurricular_Activities",
]


def load_default_data() -> pd.DataFrame:
    if not DEFAULT_DATA_PATH.exists():
        raise FileNotFoundError(
            f"Default dataset not found: {DEFAULT_DATA_PATH}. "
            "Run python generate_dataset.py."
        )
    return pd.read_csv(DEFAULT_DATA_PATH)


def validate_columns(data: pd.DataFrame, required: Iterable[str] = REQUIRED_COLUMNS) -> list[str]:
    return sorted(set(required) - set(data.columns))


def validate_uploaded_csv(uploaded_file) -> tuple[pd.DataFrame | None, str | None]:
    try:
        data = pd.read_csv(uploaded_file)
    except (OSError, UnicodeDecodeError, ValueError, pd.errors.ParserError) as exc:
        return None, f"The file could not be read as CSV: {exc}"

    missing = validate_columns(data)
    if missing:
        return None, "Missing required columns: " + ", ".join(missing)
    if data.empty:
        return None, "The uploaded CSV contains no data rows."

    for column in NUMERIC_COLUMNS:
        converted = pd.to_numeric(data[column], errors="coerce")
        invalid = data[column].notna() & converted.isna()
        if invalid.any():
            return None, f"Column '{column}' must contain numeric values."
        data[column] = converted

    if data["Age"].dropna().empty:
        return None, "Column 'Age' must contain at least one numeric value."
    if data["Exam_Score"].dropna().empty:
        return None, "Column 'Exam_Score' must contain at least one numeric value."
    if not data["Exam_Score"].dropna().between(0, 100).all():
        return None, "Column 'Exam_Score' values must be between 0 and 100."

    for column in CATEGORICAL_COLUMNS:
        data[column] = data[column].astype("string")
        if data[column].dropna().empty:
            return None, f"Column '{column}' must contain at least one value."

    return data, None


def get_active_data() -> pd.DataFrame:
    if "uploaded_data" in st.session_state:
        return st.session_state["uploaded_data"].copy()
    return load_default_data()


def reset_uploaded_data() -> None:
    st.session_state.pop("uploaded_data", None)
