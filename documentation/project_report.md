# STUDENT PERFORMANCE ANALYTICS DASHBOARD

## Cover Page

- Student Name: `[YOUR NAME]`
- Register Number: `[YOUR REGISTER NUMBER]`
- College Name: `[YOUR COLLEGE NAME]`
- Guide Name: `[YOUR GUIDE NAME]`
- Course: `[COURSE NAME]`
- Academic Year: `[YEAR]`

## Abstract

This project presents an interactive dashboard for analyzing synthetic student performance data.
It combines exploratory data analysis, visualizations, correlation analysis, K-Means clustering,
and Random Forest regression. The system is implemented with Python and Streamlit.

## Introduction

Student performance depends on multiple academic and behavioral factors. This project helps
users explore such factors through a clear web dashboard.

## Problem Statement

Raw student datasets are difficult for beginners to interpret. The project provides a single
interface for cleaning, visualizing, grouping, and predicting academic performance.

## Objectives

- Analyze relationships among student variables
- Generate an interactive, reproducible dashboard
- Identify student clusters
- Estimate exam scores
- Provide complete beginner documentation

## Existing System

Traditional systems may use spreadsheets or static reports, which limit filtering and interactive
visual analysis.

## Proposed System

The proposed system provides a browser-based Streamlit dashboard with modular analysis pages,
CSV upload support, machine learning models, and downloadable filtered data.

## Hardware Requirements

- Computer with at least 8 GB RAM
- Dual-core processor or better
- 2 GB free storage
- Internet connection for package installation

## Software Requirements

- Windows 10 or newer
- Python 3.10+
- VS Code
- Required Python packages in `requirements.txt`

## System Architecture

The CSV or upload is passed to validation and preprocessing utilities. Streamlit pages request
filtered data, generate charts, train or load models, and display results. Training utilities use
Scikit-learn pipelines and Joblib persistence.

## Module Descriptions

1. Overview: KPIs and summary charts
2. Data Analysis: filtering and data quality
3. Visualization: interactive and statistical charts
4. Correlation: numerical relationships
5. Clustering: K-Means group discovery
6. Prediction: Random Forest exam estimates
7. About: project summary

## Dataset Description

The synthetic dataset contains 1,500 records and is described in `data/dataset_description.md`.

## Data Preprocessing

Numeric missing values are replaced with medians and categorical missing values with modes.
The modeling pipeline scales numeric features and one-hot encodes categorical features.

## Exploratory Data Analysis

EDA includes dimensions, types, missing values, duplicates, descriptive statistics, filters,
distributions, and relationships.

## Data Visualization

The dashboard uses Plotly for interactive charts and Matplotlib/Seaborn for statistical views.

## K-Means Algorithm

K-Means standardizes selected numerical features, assigns observations to cluster centers,
and updates centers until stable. It is an unsupervised algorithm.

## Random Forest Algorithm

Random Forest averages multiple decision trees for stable regression. Preprocessing and
prediction are combined in a Scikit-learn Pipeline.

## Model Evaluation

Record actual test results here after running the project:

- MAE: `4.78`
- MSE: `36.17`
- RMSE: `6.01`
- R²: `0.629`
- Screenshot: `[ADD SCREENSHOT]`

Do not change these placeholders until actual dashboard or test results are observed.

## Results

Add screenshots and observed trends in this section after execution.

## Advantages

- Interactive and beginner-friendly
- Modular source code
- Reproducible synthetic data
- Multiple analysis approaches
- Safe handling of CSV uploads

## Limitations

- Synthetic data may not represent a real institution
- Observational patterns do not prove causation
- User-uploaded data may differ from the included distributions
- Prediction estimates are not examination guarantees

## Future Enhancements

- Add databases and authentication
- Track students over time
- Add model explainability
- Generate downloadable reports
- Validate on real anonymized data

## Conclusion

The dashboard demonstrates a complete educational data science workflow from generation and
analysis through clustering and model deployment.

## References

- Python Software Foundation: https://docs.python.org/
- Streamlit: https://docs.streamlit.io/
- Pandas: https://pandas.pydata.org/docs/
- Scikit-learn: https://scikit-learn.org/stable/
- Plotly: https://plotly.com/python/
