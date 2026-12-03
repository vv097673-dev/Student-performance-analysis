"""Shared dashboard layout, dataset controls, and overview rendering."""

import hashlib
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

from utils.data_loader import get_active_data, reset_uploaded_data, validate_uploaded_csv


PROJECT_ROOT = Path(__file__).resolve().parent.parent
CSS_PATH = PROJECT_ROOT / "assets" / "custom.css"


def apply_dashboard_style() -> None:
    if CSS_PATH.is_file():
        st.markdown(
            f"<style>{CSS_PATH.read_text(encoding='utf-8')}</style>",
            unsafe_allow_html=True,
        )


def render_page_header(title: str, subtitle: str) -> None:
    mascot_markup = """
      <aside class="study-mascot" aria-label="Dino the study buddy">
        <div class="mascot-speech">
          <strong>Dino says</strong>
          <span>I ate my homework. It had a lot of tough problems!</span>
        </div>
        <div class="mascot-avatar" role="img" aria-label="A dinosaur wearing a graduation cap">
          🦖<span class="mascot-cap">🎓</span>
        </div>
      </aside>
    """
    st.markdown(
        f"""
        <header class="page-header has-mascot">
          <div class="page-kicker">STUDENT PERFORMANCE ANALYTICS</div>
          <h1>{title}</h1>
          <p>{subtitle}</p>
          {mascot_markup}
        </header>
        """,
        unsafe_allow_html=True,
    )


def _restore_default_dataset() -> None:
    reset_uploaded_data()
    st.session_state.pop("_dashboard_upload_signature", None)
    st.session_state.pop("dashboard_csv_upload", None)


def render_dataset_sidebar() -> pd.DataFrame:
    with st.sidebar:
        st.markdown(
            '<div class="sidebar-brand"><span>✦</span> Student Insights</div>',
            unsafe_allow_html=True,
        )
        st.caption("Explore academic patterns in your dataset.")
        st.file_uploader(
            "Upload student data",
            type=["csv"],
            key="dashboard_csv_upload",
            help="The CSV must include the required student performance columns.",
        )
        uploaded = st.session_state.get("dashboard_csv_upload")
        if uploaded is not None:
            contents = uploaded.getvalue()
            signature = hashlib.sha256(contents).hexdigest()
            if signature != st.session_state.get("_dashboard_upload_signature"):
                uploaded_data, error = validate_uploaded_csv(uploaded)
                if error:
                    st.error(error)
                else:
                    st.session_state["uploaded_data"] = uploaded_data
                    st.session_state["_dashboard_upload_signature"] = signature
                    st.session_state.pop("model_results", None)
                    st.success("Uploaded dataset is active.")

        if st.session_state.get("uploaded_data") is not None:
            st.button(
                "Restore default dataset",
                on_click=_restore_default_dataset,
                use_container_width=True,
            )
        return get_active_data()


def filter_dashboard_data(data: pd.DataFrame) -> tuple[pd.DataFrame, int]:
    with st.sidebar.expander("Dashboard filters", expanded=True):
        age_values = pd.to_numeric(data["Age"], errors="coerce").dropna()
        score_values = pd.to_numeric(data["Exam_Score"], errors="coerce").dropna()
        if age_values.empty or score_values.empty:
            st.warning("The uploaded data needs valid Age and Exam_Score values to use these filters.")
            return data.iloc[0:0].copy(), 40

        age_min, age_max = int(age_values.min()), int(age_values.max())
        score_min, score_max = float(score_values.min()), float(score_values.max())

        if age_min < age_max:
            age_range = st.slider(
                "Age range",
                min_value=age_min,
                max_value=age_max,
                value=(age_min, age_max),
                key="dashboard_age_filter",
            )
        else:
            age_range = (age_min, age_max)
            st.caption(f"Age is fixed at {age_min}.")
        if score_min < score_max:
            score_range = st.slider(
                "Exam score range",
                min_value=score_min,
                max_value=score_max,
                value=(score_min, score_max),
                key="dashboard_score_filter",
            )
        else:
            score_range = (score_min, score_max)
            st.caption(f"Exam score is fixed at {score_min:g}.")
        gender_options = sorted(data["Gender"].dropna().astype(str).unique())
        genders = st.multiselect(
            "Gender",
            options=gender_options,
            default=gender_options,
            key="dashboard_gender_filter",
        )
        threshold = st.slider(
            "Passing threshold",
            min_value=0,
            max_value=100,
            value=40,
            key="dashboard_passing_threshold",
        )

    filtered = data[
        pd.to_numeric(data["Age"], errors="coerce").between(*age_range)
        & pd.to_numeric(data["Exam_Score"], errors="coerce").between(*score_range)
        & data["Gender"].astype("string").isin(genders)
    ].copy()
    return filtered, threshold


def render_overview(data: pd.DataFrame) -> None:
    filtered, threshold = filter_dashboard_data(data)
    if filtered.empty:
        st.warning("No students match these filters. Adjust the sidebar filters to continue.")
        return

    pass_percentage = (filtered["Exam_Score"] >= threshold).mean() * 100
    below_threshold = int((filtered["Exam_Score"] < threshold).sum())
    metrics = st.columns(4)
    metrics[0].metric("Students", f"{len(filtered):,}", f"of {len(data):,} records")
    metrics[1].metric("Average exam score", f"{filtered['Exam_Score'].mean():.1f}", "out of 100")
    metrics[2].metric("Average attendance", f"{filtered['Attendance_Percentage'].mean():.1f}%", "of classes")
    metrics[3].metric("Meeting threshold", f"{pass_percentage:.1f}%", f"{threshold}+ points")
    st.caption(
        f"{below_threshold:,} students in the current selection are below the "
        f"{threshold}-point threshold. Use the filters to compare groups."
    )

    st.markdown('<div class="section-heading">Performance at a glance</div>', unsafe_allow_html=True)
    left, right = st.columns(2)
    with left:
        score_chart = px.histogram(
            filtered,
            x="Exam_Score",
            color="Gender",
            nbins=24,
            barmode="overlay",
            opacity=0.82,
            title="Exam score distribution",
            labels={"Exam_Score": "Exam score", "count": "Students"},
        )
        score_chart.update_layout(template="plotly_dark", height=360, margin=dict(t=55, b=20))
        st.plotly_chart(score_chart, use_container_width=True, theme=None)
    with right:
        style_scores = (
            filtered.groupby("Learning_Style", as_index=False)["Exam_Score"]
            .mean()
            .sort_values("Exam_Score", ascending=False)
        )
        style_chart = px.bar(
            style_scores,
            x="Learning_Style",
            y="Exam_Score",
            color="Exam_Score",
            color_continuous_scale=["#6574cd", "#38bdf8", "#34d399"],
            text_auto=".1f",
            title="Average score by learning style",
            labels={"Learning_Style": "Learning style", "Exam_Score": "Average score"},
        )
        style_chart.update_layout(template="plotly_dark", height=360, margin=dict(t=55, b=20))
        st.plotly_chart(style_chart, use_container_width=True, theme=None)

    left, right = st.columns(2)
    with left:
        scatter_options = {}
        if len(filtered) >= 3:
            scatter_options["trendline"] = "ols"
        scatter = px.scatter(
            filtered,
            x="Study_Hours_Per_Day",
            y="Exam_Score",
            color="Gender",
            hover_data=["Student_ID", "Attendance_Percentage", "Learning_Style"],
            opacity=0.72,
            title="Study time and exam results",
            labels={"Study_Hours_Per_Day": "Study hours per day", "Exam_Score": "Exam score"},
            **scatter_options,
        )
        scatter.update_layout(template="plotly_dark", height=360, margin=dict(t=55, b=20))
        st.plotly_chart(scatter, use_container_width=True, theme=None)
    with right:
        attendance = (
            filtered.groupby("Gender", as_index=False)["Attendance_Percentage"]
            .mean()
            .sort_values("Attendance_Percentage", ascending=False)
        )
        attendance_chart = px.bar(
            attendance,
            x="Gender",
            y="Attendance_Percentage",
            color="Gender",
            text_auto=".1f",
            title="Average attendance by gender",
            labels={"Attendance_Percentage": "Attendance (%)"},
        )
        attendance_chart.update_layout(template="plotly_dark", height=360, margin=dict(t=55, b=20))
        st.plotly_chart(attendance_chart, use_container_width=True, theme=None)

    st.markdown('<div class="section-heading">Explore the 3D performance landscape</div>', unsafe_allow_html=True)
    st.caption(
        "Rotate, zoom, and hover over points to inspect how study time and attendance "
        "relate to student outcomes."
    )
    landscape_controls = st.columns(2)
    with landscape_controls[0]:
        z_options = {
            "Exam score": "Exam_Score",
            "Previous scores": "Previous_Scores",
            "Assignment completion": "Assignment_Completion",
        }
        z_label = st.selectbox(
            "Vertical axis",
            options=list(z_options),
            key="dashboard_3d_vertical_axis",
        )
    with landscape_controls[1]:
        color_options = {
            "Motivation": "Motivation_Level",
            "Learning style": "Learning_Style",
            "Gender": "Gender",
            "Stress": "Stress_Level",
        }
        color_label = st.selectbox(
            "Color points by",
            options=list(color_options),
            key="dashboard_3d_color_group",
        )

    z_column = z_options[z_label]
    color_column = color_options[color_label]
    landscape_data = filtered.dropna(
        subset=["Study_Hours_Per_Day", "Attendance_Percentage", z_column, color_column]
    )
    if landscape_data.empty:
        st.info("The selected fields do not have enough complete records for a 3D chart.")
    else:
        landscape = px.scatter_3d(
            landscape_data,
            x="Study_Hours_Per_Day",
            y="Attendance_Percentage",
            z=z_column,
            color=color_column,
            hover_name="Student_ID",
            hover_data=["Exam_Score", "Motivation_Level", "Learning_Style"],
            opacity=0.82,
            title=f"{z_label} by study time and attendance",
            labels={
                "Study_Hours_Per_Day": "Study hours per day",
                "Attendance_Percentage": "Attendance (%)",
                z_column: z_label,
                color_column: color_label,
            },
        )
        landscape.update_layout(
            template="plotly_dark",
            height=580,
            margin=dict(l=0, r=0, t=55, b=0),
            paper_bgcolor="rgba(0,0,0,0)",
            scene=dict(
                bgcolor="rgba(12,18,31,0.65)",
                xaxis=dict(backgroundcolor="rgba(19,30,49,0.8)", gridcolor="#34445d"),
                yaxis=dict(backgroundcolor="rgba(19,30,49,0.8)", gridcolor="#34445d"),
                zaxis=dict(backgroundcolor="rgba(19,30,49,0.8)", gridcolor="#34445d"),
                camera=dict(eye=dict(x=1.55, y=1.55, z=1.2)),
            ),
        )
        st.plotly_chart(landscape, use_container_width=True, theme=None)

    st.markdown('<div class="section-heading">What stands out?</div>', unsafe_allow_html=True)
    insight_columns = st.columns(3)
    study_correlation = filtered["Study_Hours_Per_Day"].corr(filtered["Exam_Score"])
    correlation_text = (
        f"{study_correlation:+.2f}" if pd.notna(study_correlation) else "Unavailable"
    )
    insight_columns[0].metric("Study / score correlation", correlation_text)
    insight_columns[1].metric("Students below threshold", f"{below_threshold:,}")
    if style_scores.empty:
        insight_columns[2].metric("Highest average by learning style", "Unavailable")
    else:
        best_style = style_scores.iloc[0]
        insight_columns[2].metric(
            "Highest average by learning style",
            f"{best_style['Exam_Score']:.1f}",
            str(best_style["Learning_Style"]),
        )
    st.caption(
        "Correlation summarizes association, not cause. Group averages are descriptive "
        "and should not be used to judge individual students."
    )

    st.markdown('<div class="section-heading">Compare performance groups</div>', unsafe_allow_html=True)
    score_bands = filtered.assign(
        Score_Band=pd.cut(
            filtered["Exam_Score"],
            bins=[-float("inf"), 40, 60, 75, 90, float("inf")],
            labels=["Up to 40", "40-60", "60-75", "75-90", "Above 90"],
        )
    )
    band_counts = (
        score_bands["Score_Band"]
        .value_counts(sort=False)
        .rename_axis("Score range")
        .reset_index(name="Students")
    )
    motivation_scores = (
        filtered.groupby("Motivation_Level", as_index=False, observed=True)["Exam_Score"]
        .mean()
        .sort_values("Exam_Score", ascending=False)
    )
    left, right = st.columns(2)
    with left:
        bands_chart = px.bar(
            band_counts,
            x="Score range",
            y="Students",
            color="Students",
            color_continuous_scale=["#394b8c", "#38bdf8", "#45d6d0"],
            title="Students by score band",
        )
        bands_chart.update_layout(template="plotly_dark", height=350, margin=dict(t=55, b=20))
        st.plotly_chart(bands_chart, use_container_width=True, theme=None)
    with right:
        motivation_chart = px.bar(
            motivation_scores,
            x="Motivation_Level",
            y="Exam_Score",
            color="Motivation_Level",
            text_auto=".1f",
            title="Average exam score by motivation",
            labels={"Motivation_Level": "Motivation", "Exam_Score": "Average score"},
        )
        motivation_chart.update_layout(template="plotly_dark", height=350, margin=dict(t=55, b=20))
        st.plotly_chart(motivation_chart, use_container_width=True, theme=None)

    st.markdown('<div class="section-heading">Student habits and wellbeing</div>', unsafe_allow_html=True)
    characteristic_options = {
        "Stress level": "Stress_Level",
        "Motivation level": "Motivation_Level",
        "Learning style": "Learning_Style",
        "Internet access": "Internet_Access",
    }
    characteristic_label = st.selectbox(
        "Compare exam scores by",
        options=list(characteristic_options),
        key="dashboard_characteristic",
    )
    characteristic_column = characteristic_options[characteristic_label]
    characteristic_data = filtered.dropna(subset=[characteristic_column, "Exam_Score"])
    left, right = st.columns(2)
    with left:
        if characteristic_data.empty:
            st.info(f"No complete records are available for {characteristic_label.lower()}.")
        else:
            characteristic_chart = px.violin(
                characteristic_data,
                x=characteristic_column,
                y="Exam_Score",
                color=characteristic_column,
                box=True,
                points="outliers",
                title=f"Exam score spread by {characteristic_label.lower()}",
                labels={characteristic_column: characteristic_label, "Exam_Score": "Exam score"},
            )
            characteristic_chart.update_layout(
                template="plotly_dark",
                height=390,
                margin=dict(t=55, b=20),
                showlegend=False,
            )
            st.plotly_chart(characteristic_chart, use_container_width=True, theme=None)
    with right:
        habit_data = filtered.dropna(subset=["Assignment_Completion", "Exam_Score"])
        if habit_data.empty:
            st.info("No complete assignment and exam records are available.")
        else:
            habit_chart = px.scatter(
                habit_data,
                x="Assignment_Completion",
                y="Exam_Score",
                color="Motivation_Level",
                hover_name="Student_ID",
                hover_data=["Study_Hours_Per_Day", "Attendance_Percentage"],
                title="Assignment completion and exam score",
                labels={
                    "Assignment_Completion": "Assignments completed (%)",
                    "Exam_Score": "Exam score",
                },
                opacity=0.76,
            )
            habit_chart.update_layout(template="plotly_dark", height=390, margin=dict(t=55, b=20))
            st.plotly_chart(habit_chart, use_container_width=True, theme=None)

    st.markdown('<div class="section-heading">Student records</div>', unsafe_allow_html=True)
    record_view = st.radio(
        "Choose records",
        options=["Highest scores", "Needs attention"],
        horizontal=True,
        key="dashboard_record_view",
    )
    record_count = st.slider(
        "Top records to show",
        min_value=5,
        max_value=25,
        value=10,
        step=5,
        key="dashboard_top_records",
    )
    if record_view == "Needs attention":
        records = filtered.nsmallest(record_count, "Exam_Score")
    else:
        records = filtered.nlargest(record_count, "Exam_Score")
    st.dataframe(
        records,
        use_container_width=True,
        hide_index=True,
    )
    st.download_button(
        "Download these records",
        records.to_csv(index=False).encode("utf-8"),
        "student_performance_selection.csv",
        "text/csv",
    )
