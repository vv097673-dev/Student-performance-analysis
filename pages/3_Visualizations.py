import sys
from pathlib import Path

import matplotlib.pyplot as plt
import plotly.express as px
import seaborn as sns
import streamlit as st

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from utils.dashboard import (
    apply_dashboard_style,
    filter_dashboard_data,
    render_dataset_sidebar,
    render_page_header,
)
from utils.visualizations import score_distribution

st.set_page_config(page_title="Visualizations", page_icon="📈", layout="wide")
apply_dashboard_style()
data = render_dataset_sidebar()
render_page_header(
    "Visualize student outcomes",
    "Choose a chart and use the sidebar filters to compare patterns across student groups.",
)
data, _ = filter_dashboard_data(data)
if data.empty:
    st.warning("No students match these filters. Adjust the sidebar filters to continue.")
    st.stop()

chart = st.selectbox("Choose a chart", [
    "Exam score histogram",
    "Gender distribution",
    "Average exam score by gender",
    "Learning style box plot",
    "Study hours vs exam score",
    "Attendance vs exam score",
    "Motivation vs exam score",
    "Assignment completion",
    "Technology usage",
    "Age distribution",
])

if chart == "Exam score histogram":
    st.plotly_chart(score_distribution(data), use_container_width=True, theme=None)
elif chart == "Gender distribution":
    counts = data["Gender"].value_counts().reset_index()
    counts.columns = ["Gender", "Count"]
    fig = px.pie(counts, names="Gender", values="Count", title="Gender Distribution")
elif chart == "Average exam score by gender":
    summary = data.groupby("Gender", as_index=False)["Exam_Score"].mean()
    fig = px.bar(summary, x="Gender", y="Exam_Score", text_auto=".1f",
                 title="Average Exam Score by Gender")
elif chart == "Learning style box plot":
    fig = px.box(data, x="Learning_Style", y="Exam_Score", color="Learning_Style",
                 title="Exam Scores by Learning Style")
elif chart == "Study hours vs exam score":
    fig = px.scatter(data, x="Study_Hours_Per_Day", y="Exam_Score",
                     color="Learning_Style", trendline="ols",
                     title="Study Hours vs Exam Scores")
elif chart == "Attendance vs exam score":
    fig = px.scatter(data, x="Attendance_Percentage", y="Exam_Score",
                     color="Motivation_Level", trendline="ols",
                     title="Attendance vs Exam Scores")
elif chart == "Motivation vs exam score":
    summary = data.groupby("Motivation_Level", as_index=False)["Exam_Score"].mean()
    fig = px.bar(summary, x="Motivation_Level", y="Exam_Score", text_auto=".1f",
                 category_orders={"Motivation_Level": ["Low", "Medium", "High"]},
                 title="Average Exam Score by Motivation")
elif chart == "Assignment completion":
    fig = px.histogram(data, x="Assignment_Completion", color="Motivation_Level",
                       barmode="overlay", nbins=20,
                       title="Assignment Completion Distribution")
elif chart == "Technology usage":
    fig = px.scatter(data, x="Technology_Usage_Hours", y="Exam_Score",
                     color="Internet_Access", trendline="ols",
                     title="Technology Usage vs Exam Scores")
else:
    fig = px.histogram(data, x="Age", nbins=8, title="Age Distribution")

if chart not in ("Exam score histogram",):
    fig.update_layout(template="plotly_dark")
    st.plotly_chart(fig, use_container_width=True, theme=None)

st.subheader("Matplotlib / Seaborn View")
if st.checkbox("Show Seaborn study-hours chart"):
    fig, ax = plt.subplots(figsize=(9, 5))
    sns.scatterplot(data=data, x="Study_Hours_Per_Day", y="Exam_Score",
                    hue="Gender", alpha=0.65, ax=ax)
    ax.set_title("Study Hours and Exam Scores")
    st.pyplot(fig)
