import sys
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from utils.dashboard import apply_dashboard_style, render_dataset_sidebar, render_page_header

st.set_page_config(page_title="Student Clustering", page_icon="🧩", layout="wide")
apply_dashboard_style()
data = render_dataset_sidebar()
render_page_header(
    "Discover student segments",
    "Cluster students with similar study and performance patterns, then inspect each group's profile.",
)

default_features = [
    "Study_Hours_Per_Day",
    "Attendance_Percentage",
    "Assignment_Completion",
    "Previous_Scores",
    "Exam_Score",
]
numeric = data.select_dtypes(include="number").columns.tolist()
features = st.multiselect("Numerical features", numeric, default=default_features)
cluster_count = st.slider("Number of clusters", 2, 6, 3)

if len(features) >= 2:
    clean = data[features].dropna()
    if len(clean) < 2:
        st.warning("At least two complete student records are needed for clustering.")
        st.stop()
    effective_cluster_count = min(cluster_count, len(clean))
    if effective_cluster_count < cluster_count:
        st.info(f"Using {effective_cluster_count} clusters because only {len(clean)} records are available.")
    scaled = StandardScaler().fit_transform(clean)
    model = KMeans(n_clusters=effective_cluster_count, random_state=42, n_init=10)
    assignments = model.fit_predict(scaled)

    clustered = clean.copy()
    clustered["Cluster"] = assignments
    cluster_means = clustered.groupby("Cluster")[features].mean()

    def label_for_cluster(row):
        if "Exam_Score" not in row:
            return "Needs Academic Support Group"
        score = row["Exam_Score"]
        if score >= cluster_means["Exam_Score"].quantile(0.67):
            return "High Performance Group"
        if score >= cluster_means["Exam_Score"].quantile(0.34):
            return "Moderate Performance Group"
        return "Needs Academic Support Group"

    cluster_means["Group Label"] = cluster_means.apply(label_for_cluster, axis=1)
    clustered["Group Label"] = clustered["Cluster"].map(
        cluster_means["Group Label"].to_dict()
    )

    st.subheader("Cluster Sizes")
    size_table = clustered["Group Label"].value_counts().reset_index()
    size_table.columns = ["Group", "Students"]
    st.bar_chart(size_table.set_index("Group"))

    coordinates = PCA(n_components=2, random_state=42).fit_transform(scaled)
    plot_data = pd.DataFrame({
        "PCA 1": coordinates[:, 0],
        "PCA 2": coordinates[:, 1],
        "Group": clustered["Group Label"],
        "Exam Score": clustered["Exam_Score"] if "Exam_Score" in clustered else None,
    })
    fig = px.scatter(plot_data, x="PCA 1", y="PCA 2", color="Group",
                     title="Student Clusters (PCA View)", hover_data=["Exam Score"])
    fig.update_layout(template="plotly_dark")
    st.plotly_chart(fig, use_container_width=True, theme=None)

    st.subheader("Average Exam Score by Cluster")
    exam_summary = cluster_means.reset_index()
    if "Exam_Score" in exam_summary:
        st.dataframe(
            exam_summary[["Cluster", "Exam_Score", "Group Label"]].sort_values("Exam_Score"),
            use_container_width=True,
        )

    st.subheader("Cluster Characteristics")
    st.dataframe(cluster_means.round(2), use_container_width=True)
    st.dataframe(clustered.head(25), use_container_width=True)

    st.caption(
        "K-Means finds groups with similar selected values. Labels summarize cluster "
        "statistics and are not definitive judgments about individual students."
    )
else:
    st.warning("Select at least two numerical features.")
