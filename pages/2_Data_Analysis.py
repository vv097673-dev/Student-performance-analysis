import sys
from pathlib import Path

import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from utils.dashboard import apply_dashboard_style, render_dataset_sidebar, render_page_header
from utils.preprocessing import numeric_summary

st.set_page_config(page_title="Data Analysis", page_icon="📊", layout="wide")
apply_dashboard_style()
data = render_dataset_sidebar()
render_page_header(
    "Explore the dataset",
    "Filter student records, inspect data quality, and download the exact slice you need.",
)

st.subheader("Interactive Filters")
filtered = data.copy()
filter_columns = st.columns(5)
with filter_columns[0]:
    age_min, age_max = int(data["Age"].min()), int(data["Age"].max())
    if age_min < age_max:
        age_range = st.slider("Age", age_min, age_max, (age_min, age_max))
    else:
        age_range = (age_min, age_max)
        st.caption(f"All records have age {age_min}.")
with filter_columns[1]:
    gender_options = sorted(data["Gender"].dropna().astype(str).unique())
    genders = st.multiselect("Gender", gender_options, default=gender_options)
with filter_columns[2]:
    motivation_options = sorted(data["Motivation_Level"].dropna().astype(str).unique())
    motivations = st.multiselect("Motivation", motivation_options, default=motivation_options)
with filter_columns[3]:
    stress_options = sorted(data["Stress_Level"].dropna().astype(str).unique())
    stresses = st.multiselect("Stress", stress_options, default=stress_options)
with filter_columns[4]:
    style_options = sorted(data["Learning_Style"].dropna().astype(str).unique())
    styles = st.multiselect("Learning style", style_options, default=style_options)

filtered = filtered[
    filtered["Age"].between(*age_range)
    & filtered["Gender"].astype("string").isin(genders)
    & filtered["Motivation_Level"].astype("string").isin(motivations)
    & filtered["Stress_Level"].astype("string").isin(stresses)
    & filtered["Learning_Style"].astype("string").isin(styles)
]

metric_columns = st.columns(4)
metric_columns[0].metric("Rows", f"{filtered.shape[0]:,}")
metric_columns[1].metric("Columns", filtered.shape[1])
metric_columns[2].metric("Missing cells", int(filtered.isna().sum().sum()))
metric_columns[3].metric("Duplicate rows", int(filtered.duplicated().sum()))

tab1, tab2, tab3, tab4 = st.tabs(["Dataset", "Data Types", "Missing & Duplicates", "Statistics"])
with tab1:
    st.dataframe(filtered, use_container_width=True, height=450)
    st.download_button(
        "Download filtered CSV",
        filtered.to_csv(index=False).encode("utf-8"),
        "filtered_student_performance.csv",
        "text/csv",
    )
with tab2:
    st.dataframe(pd.DataFrame({
        "Column": filtered.dtypes.index,
        "Data Type": [str(value) for value in filtered.dtypes.values],
    }), use_container_width=True)
with tab3:
    missing = filtered.isna().sum().reset_index()
    missing.columns = ["Column", "Missing values"]
    st.dataframe(missing, use_container_width=True)
    st.write("Duplicate rows:", int(filtered.duplicated().sum()))
with tab4:
    summary = numeric_summary(filtered)
    st.dataframe(summary, use_container_width=True)
