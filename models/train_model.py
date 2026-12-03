"""Train and evaluate the exam score prediction model."""
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

from utils.data_loader import DEFAULT_DATA_PATH
from utils.metrics import regression_metrics
from utils.preprocessing import build_prediction_preprocessor


NUMERICAL_FEATURES = [
    "Study_Hours_Per_Day",
    "Attendance_Percentage",
    "Assignment_Completion",
    "Previous_Scores",
    "Age",
    "Technology_Usage_Hours",
]
CATEGORICAL_FEATURES = [
    "Gender",
    "Learning_Style",
    "Motivation_Level",
    "Stress_Level",
    "Internet_Access",
]
FEATURES = NUMERICAL_FEATURES + CATEGORICAL_FEATURES
MODEL_PATH = Path(__file__).resolve().parent / "saved_models" / "exam_score_model.joblib"


def train_exam_model(
    data: pd.DataFrame,
    test_size: float = 0.2,
    random_state: int = 42,
):
    data = data.dropna(subset=FEATURES + ["Exam_Score"]).copy()
    X = data[FEATURES]
    y = data["Exam_Score"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state
    )

    preprocessor = build_prediction_preprocessor(
        CATEGORICAL_FEATURES,
        NUMERICAL_FEATURES,
    )
    model = Pipeline([
        ("preprocessor", preprocessor),
        ("regressor", RandomForestRegressor(
            n_estimators=200,
            random_state=random_state,
            min_samples_leaf=2,
            n_jobs=-1,
        )),
    ])
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    metrics = regression_metrics(y_test, predictions)
    return model, X_test, y_test, predictions, metrics


def save_model(model, path: Path = MODEL_PATH) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, path)


def train_and_save(data: pd.DataFrame | None = None) -> tuple:
    if data is None:
        data = pd.read_csv(DEFAULT_DATA_PATH)
    model, X_test, y_test, predictions, metrics = train_exam_model(data)
    save_model(model)
    return model, X_test, y_test, predictions, metrics


if __name__ == "__main__":
    _, _, _, _, scores = train_and_save()
    print("Model trained and saved.")
    print(scores)
