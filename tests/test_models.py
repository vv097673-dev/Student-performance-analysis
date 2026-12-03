from pathlib import Path
import tempfile

from generate_dataset import generate_dataset
from models.prediction import predict_exam_score
from models.train_model import (
    train_exam_model,
    save_model,
    FEATURES,
)
import joblib
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler


def test_random_forest_training_and_prediction():
    data = generate_dataset(300)
    model, _, y_test, predictions, metrics = train_exam_model(data)
    assert len(y_test) == len(predictions)
    assert set(("MAE", "MSE", "RMSE", "R2")).issubset(metrics)
    student = data[FEATURES].iloc[0].to_dict()
    score = predict_exam_score(model, student)
    assert 0 <= score <= 100


def test_model_save_and_load():
    data = generate_dataset(300)
    model, _, _, _, _ = train_exam_model(data)
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "model.joblib"
        save_model(model, path)
        loaded = joblib.load(path)
        assert loaded is not None


def test_kmeans_clustering():
    data = generate_dataset(300)
    features = ["Study_Hours_Per_Day", "Attendance_Percentage", "Exam_Score"]
    scaled = StandardScaler().fit_transform(data[features])
    assignments = KMeans(n_clusters=3, random_state=42, n_init=10).fit_predict(scaled)
    assert len(set(assignments)) == 3
