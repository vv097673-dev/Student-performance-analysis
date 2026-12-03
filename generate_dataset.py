"""Generate a reproducible synthetic student performance dataset."""
from pathlib import Path

import numpy as np
import pandas as pd


SEED = 42
N_RECORDS = 1500
DATA_PATH = Path(__file__).resolve().parent / "data" / "student_performance.csv"


def generate_dataset(n_records: int = N_RECORDS, seed: int = SEED) -> pd.DataFrame:
    rng = np.random.default_rng(seed)

    age = rng.integers(16, 23, n_records)
    gender = rng.choice(["Female", "Male", "Non-binary"], n_records, p=[0.47, 0.49, 0.04])
    study_hours = np.clip(rng.normal(4.1, 1.7, n_records), 0.5, 10)
    attendance = np.clip(rng.normal(78, 13, n_records), 40, 100)
    assignment_completion = np.clip(rng.normal(78, 18, n_records), 20, 100)
    previous_scores = np.clip(rng.normal(68, 14, n_records), 20, 100)

    learning_style = rng.choice(
        ["Visual", "Auditory", "Reading/Writing", "Kinesthetic"],
        n_records,
    )
    motivation = rng.choice(["Low", "Medium", "High"], n_records, p=[0.18, 0.55, 0.27])
    stress = rng.choice(["Low", "Medium", "High"], n_records, p=[0.25, 0.55, 0.20])
    internet_access = rng.choice(["Yes", "No"], n_records, p=[0.86, 0.14])
    parental_education = rng.choice(
        ["Below Secondary", "Secondary", "Diploma", "Bachelor", "Postgraduate"],
        n_records,
        p=[0.10, 0.24, 0.28, 0.27, 0.11],
    )
    extracurricular = rng.choice(["No", "Yes"], n_records, p=[0.42, 0.58])
    technology_usage = np.clip(rng.normal(3.8, 1.8, n_records), 0.5, 10)

    motivation_bonus = np.select(
        [motivation == "Low", motivation == "Medium", motivation == "High"],
        [-4.0, 0.0, 4.0],
    )
    stress_penalty = np.select(
        [stress == "Low", stress == "Medium", stress == "High"],
        [2.0, 0.0, -4.0],
    )
    internet_bonus = np.where(internet_access == "Yes", 1.5, -2.5)

    exam_scores = (
        0.34 * previous_scores
        + 3.1 * study_hours
        + 0.16 * attendance
        + 0.11 * assignment_completion
        + motivation_bonus
        + stress_penalty
        + internet_bonus
        - 0.08 * technology_usage
        + rng.normal(0, 5.5, n_records)
    )
    exam_scores = np.clip(exam_scores, 0, 100).round(1)

    return pd.DataFrame({
        "Student_ID": [f"STU{number:05d}" for number in range(1, n_records + 1)],
        "Age": age,
        "Gender": gender,
        "Study_Hours_Per_Day": study_hours.round(1),
        "Attendance_Percentage": attendance.round(1),
        "Assignment_Completion": assignment_completion.round(1),
        "Previous_Scores": previous_scores.round(1),
        "Exam_Score": exam_scores,
        "Learning_Style": learning_style,
        "Motivation_Level": motivation,
        "Stress_Level": stress,
        "Internet_Access": internet_access,
        "Parental_Education": parental_education,
        "Extracurricular_Activities": extracurricular,
        "Technology_Usage_Hours": technology_usage.round(1),
    })


def main() -> None:
    DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    generate_dataset().to_csv(DATA_PATH, index=False)
    print(f"Generated {N_RECORDS} records at {DATA_PATH}")


if __name__ == "__main__":
    main()
