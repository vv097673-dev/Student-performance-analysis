"""Safe model loading and prediction helpers."""
from pathlib import Path

import joblib
import pandas as pd

from models.train_model import FEATURES, MODEL_PATH


def load_model(path: Path = MODEL_PATH):
    if not path.exists():
        raise FileNotFoundError(
            f"Model not found at {path}. Run python models/train_model.py."
        )
    return joblib.load(path)


def predict_exam_score(model, student: dict) -> float:
    missing = set(FEATURES) - set(student)
    if missing:
        raise ValueError("Missing prediction fields: " + ", ".join(sorted(missing)))
    input_frame = pd.DataFrame([student])[FEATURES]
    prediction = float(model.predict(input_frame)[0])
    return round(max(0.0, min(100.0, prediction)), 1)
