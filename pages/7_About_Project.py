import sys
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from utils.dashboard import apply_dashboard_style, render_dataset_sidebar, render_page_header

st.set_page_config(page_title="About Project", page_icon="ℹ️", layout="wide")
apply_dashboard_style()
render_dataset_sidebar()
render_page_header(
    "About this project",
    "Learn how the dashboard is built and what its synthetic student dataset represents.",
)

sections = {
    "Introduction": (
        "The Student Performance Analytics Dashboard is an interactive data science mini project "
        "for exploring academic patterns and estimating exam performance."
    ),
    "Problem Statement": (
        "Educators and institutions need understandable ways to explore relationships among "
        "attendance, study habits, motivation, and academic outcomes."
    ),
    "Objectives": (
        "Explore student data, visualize trends, perform correlation analysis, segment students "
        "with K-Means, train a Random Forest regression model, and provide beginner-friendly documentation."
    ),
    "Technologies": (
        "Python 3.10+, Streamlit, Pandas, NumPy, Matplotlib, Seaborn, Plotly, "
        "Scikit-learn, and Joblib."
    ),
    "Project Features": (
        "CSV upload and validation, configurable pass threshold, interactive filters, downloadable "
        "data, K-Means clustering, model evaluation, feature importance, and score prediction."
    ),
    "Dataset Description": (
        "The included 1,500-record synthetic dataset contains demographic, study behavior, "
        "motivation, technology, and exam performance fields. See data/dataset_description.md."
    ),
    "Algorithms": (
        "K-Means clustering identifies groups with similar numerical patterns. "
        "Random Forest regression combines many decision trees to estimate exam scores."
    ),
    "Future Enhancements": (
        "Add authentication, database storage, time-series attendance tracking, explainable AI "
        "tools, automated reports, model monitoring, and institution-specific validation."
    ),
    "Conclusion": (
        "This project demonstrates an end-to-end beginner-friendly workflow from synthetic data "
        "generation through analysis, visualization, clustering, evaluation, and prediction."
    ),
}

for title, content in sections.items():
    with st.expander(title, expanded=title in ("Introduction", "Objectives")):
        st.write(content)
