from io import StringIO

import pandas as pd

from generate_dataset import generate_dataset
from utils.data_loader import validate_columns, validate_uploaded_csv


def test_dataset_generation_shape_and_ranges():
    data = generate_dataset(500)
    assert len(data) == 500
    assert data["Exam_Score"].between(0, 100).all()
    assert data["Student_ID"].is_unique


def test_required_columns_validation():
    data = pd.DataFrame({"Student_ID": ["STU00001"]})
    missing = validate_columns(data)
    assert "Exam_Score" in missing


def test_uploaded_csv_rejects_non_numeric_exam_scores():
    data = generate_dataset(3)
    data["Exam_Score"] = ["not a score", "72", "81"]

    uploaded_data, error = validate_uploaded_csv(StringIO(data.to_csv(index=False)))

    assert uploaded_data is None
    assert error == "Column 'Exam_Score' must contain numeric values."
