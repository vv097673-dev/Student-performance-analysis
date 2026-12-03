import sys
from pathlib import Path

import pandas as pd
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
from utils.visualizations import correlation_heatmap

st.set_page_config(page_title="Correlation Analysis", page_icon="🔗", layout="wide")
apply_dashboard_style()
data = render_dataset_sidebar()
render_page_header(
    "Understand feature relationships",
    "Compare numeric variables and find which factors move most closely with exam scores.",
)
data, _ = filter_dashboard_data(data)
if data.empty:
    st.warning("No students match these filters. Adjust the sidebar filters to continue.")
    st.stop()

numeric = data.select_dtypes(include="number")
selected = st.multiselect(
    "Select numerical variables",
    options=list(numeric.columns),
    default=list(numeric.columns),
)
if len(selected) >= 2:
    st.plotly_chart(correlation_heatmap(data[selected]), use_container_width=True, theme=None)
    corr = data[selected].corr()
    off_diagonal = (
        corr.index.to_numpy()[:, None] != corr.columns.to_numpy()[None, :]
    )
    pairs = corr.where(off_diagonal).stack()
    pairs = pairs.groupby(level=[0, 1]).first().sort_values(key=abs, ascending=False)
    if not pairs.empty:
        pair = pairs.index[0]
        value = pairs.iloc[0]
        direction = "positive" if value >= 0 else "negative"
        st.info(
            f"Strongest selected relationship: **{pair[0]}** and **{pair[1]}** "
            f"have a {direction} correlation of **{value:.3f}**."
        )
else:
    st.warning("Select at least two numerical variables.")
    corr = numeric.corr()

st.subheader("Correlation Details")
if len(selected) >= 2:
    exam_pairs = corr["Exam_Score"].drop("Exam_Score", errors="ignore").sort_values(
        key=abs, ascending=False
    ) if "Exam_Score" in corr else pd.Series(dtype=float)
    if not exam_pairs.empty:
        c1, c2 = st.columns(2)
        c1.write("**Positive correlations**")
        c1.dataframe(exam_pairs[exam_pairs > 0].sort_values(ascending=False))
        c2.write("**Negative correlations**")
        c2.dataframe(exam_pairs[exam_pairs < 0].sort_values())

st.caption("Correlation describes the direction and strength of a relationship. "
           "It does not prove that one variable causes another.")
