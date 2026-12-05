# Student Performance Analytics Dashboard

An interactive Data Science and Machine Learning mini project for exploring student performance,
clustering student behavior patterns, and estimating exam scores.

## Overview

The dashboard uses a reproducible synthetic dataset of 1,500 students. It provides a modern
Streamlit interface for exploratory data analysis, filtering, plotting, correlation analysis,
K-Means clustering, and Random Forest regression.

## Features

- Filterable overview metrics, interactive charts, and top-performing records
- Rotatable 3D performance landscape with configurable axes and student-group coloring
- Score-band summaries, group comparisons, and records that need attention
- Interactive student-characteristic comparisons across stress, motivation, learning style, and study habits
- CSV upload and validation shared across dashboard pages, with filtered CSV download
- Ten visualization choices using Plotly, Matplotlib, and Seaborn
- Numerical correlation matrix and relationship explanations
- Configurable K-Means clustering
- Random Forest exam score prediction
- Custom CSV upload with validation
- Responsive dark navy, blue, and purple dashboard theme

## Technologies

- Python 3.10+
- Streamlit
- Pandas and NumPy
- Plotly, Matplotlib, and Seaborn
- Scikit-learn
- Joblib
- pytest

## Folder Structure

```text
Student_Performance_Analytics/
├── app.py
├── generate_dataset.py
├── requirements.txt
├── README.md
├── data/
├── pages/
├── utils/
├── models/
├── assets/
├── tests/
└── documentation/
```

- `app.py` starts the dashboard and dataset upload controls.
- `generate_dataset.py` creates the reproducible CSV.
- `data/` contains the dataset and column documentation.
- `pages/` contains the seven dashboard modules.
- `utils/` contains loading, preprocessing, metrics, and chart helpers.
- `models/` trains, saves, loads, and evaluates machine learning models.
- `assets/` stores CSS styling.
- `tests/` contains pytest tests.
- `documentation/` contains installation and project reports.

## Installation

```powershell
python -m venv venv
venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python generate_dataset.py
python -m streamlit run app.py
```

Open `http://localhost:8501`.

## Deploy to Streamlit Community Cloud

1. Push this repository to GitHub, making sure `app.py`, `requirements.txt`, `data/`,
   `models/`, `pages/`, `utils/`, and `assets/` are included.
2. Sign in to [Streamlit Community Cloud](https://share.streamlit.io/) with GitHub and select
   **Create app**.
3. Choose this repository and branch, and set **Main file path** to `app.py`.
4. In **Advanced settings**, choose Python 3.11, then deploy.

The app loads its bundled dataset and prediction model from the repository, so no secrets or
extra deployment configuration are needed. Add any future credentials through Streamlit's
Secrets settings rather than committing them to the repository.

## Dataset

The default dataset is in `data/student_performance.csv`. Detailed fields are listed in
`data/dataset_description.md`. Generate or regenerate it with:

```powershell
python generate_dataset.py
```

## Machine Learning

### K-Means

The clustering page standardizes selected numerical features and assigns each student to one
of 2–6 clusters. It also uses PCA for a two-dimensional cluster visualization.

### Random Forest

The prediction pipeline scales numerical variables, one-hot encodes categories, and fits a
Random Forest Regressor. The model excludes `Student_ID`, uses a train/test split, reports
MAE, MSE, RMSE, and R², and saves to `models/saved_models/exam_score_model.joblib`.

Predictions are estimates and must not be treated as guaranteed exam results.

## Testing

```powershell
pytest -q
python -m compileall -q .
```

## Screenshots

Add dashboard screenshots here before submission:

1. `screenshots/overview.png`
2. `screenshots/visualizations.png`
3. `screenshots/clustering.png`
4. `screenshots/prediction.png`

## Future Enhancements

- Database integration
- Role-based access
- Time-series student monitoring
- SHAP-based explanations
- Automated PDF reports
- External model validation

## Author

Author Name: `[YOUR NAME]`
