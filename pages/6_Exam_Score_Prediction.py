import sys
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from models.prediction import load_model, predict_exam_score
from models.train_model import train_and_save
from utils.dashboard import apply_dashboard_style, render_dataset_sidebar, render_page_header

st.set_page_config(page_title="Exam Score Prediction", page_icon="🤖", layout="wide")
apply_dashboard_style()
data = render_dataset_sidebar()
render_page_header(
    "Estimate an exam score",
    "Train a Random Forest model, review its evaluation, and explore a sample prediction.",
)

try:
    model = load_model()
except FileNotFoundError:
    model = None

if st.sidebar.button("Train / retrain model"):
    try:
        with st.spinner("Training Random Forest model..."):
            model, X_test, y_test, predictions, metrics = train_and_save(data)
        st.session_state["model_results"] = (X_test, y_test, predictions, metrics)
        st.success("Model trained and saved.")
    except Exception as exc:
        st.error(f"The model could not be trained with this dataset: {exc}")

results = st.session_state.get("model_results")
if results:
    _, y_test, predictions, metrics = results
    cards = st.columns(4)
    cards[0].metric("MAE", f"{metrics['MAE']:.2f}")
    cards[1].metric("MSE", f"{metrics['MSE']:.2f}")
    cards[2].metric("RMSE", f"{metrics['RMSE']:.2f}")
    cards[3].metric("R² Score", f"{metrics['R2']:.3f}")

    actual_predicted = pd.DataFrame({
        "Actual Score": y_test,
        "Predicted Score": predictions,
    })
    fig = px.scatter(actual_predicted, x="Actual Score", y="Predicted Score",
                     title="Actual vs Predicted Exam Scores",
                     trendline="ols")
    fig.add_shape(type="line", x0=0, y0=0, x1=100, y1=100,
                  line=dict(dash="dash", color="gray"))
    fig.update_layout(template="plotly_dark")
    st.plotly_chart(fig, use_container_width=True, theme=None)

    if model is not None:
        preprocessor = model.named_steps["preprocessor"]
        forest = model.named_steps["regressor"]
        try:
            names = preprocessor.get_feature_names_out()
        except Exception:
            names = [f"Feature {i}" for i in range(len(forest.feature_importances_))]
        importance = pd.DataFrame({
            "Feature": names,
            "Importance": forest.feature_importances_,
        }).sort_values("Importance", ascending=False).head(15)
        fig = px.bar(importance, x="Importance", y="Feature", orientation="h",
                     title="Feature Importance")
        fig.update_layout(template="plotly_dark", yaxis={"categoryorder": "total ascending"})
        st.plotly_chart(fig, use_container_width=True, theme=None)
elif model is not None:
    st.info("A saved model is ready. Train or retrain it to see evaluation metrics for the active dataset.")
else:
    st.info("Train a model from the sidebar before requesting a prediction.")

st.subheader("Predict a Student's Estimated Exam Score")
form = st.form("student_prediction")
columns = form.columns(3)
with columns[0]:
    age = st.number_input("Age", 16, 22, 18)
    gender = st.selectbox("Gender", sorted(data["Gender"].dropna().astype(str).unique()))
    study_hours = st.slider("Study hours per day", 0.5, 10.0, 4.0, 0.1)
    attendance = st.slider("Attendance percentage", 40.0, 100.0, 80.0, 0.5)
with columns[1]:
    assignment = st.slider("Assignment completion", 20.0, 100.0, 80.0, 0.5)
    previous = st.slider("Previous scores", 20.0, 100.0, 68.0, 0.5)
    technology = st.slider("Technology usage hours", 0.5, 10.0, 3.8, 0.1)
    learning = st.selectbox("Learning style", sorted(data["Learning_Style"].dropna().astype(str).unique()))
with columns[2]:
    motivation = st.selectbox("Motivation", sorted(data["Motivation_Level"].dropna().astype(str).unique()))
    stress = st.selectbox("Stress", sorted(data["Stress_Level"].dropna().astype(str).unique()))
    internet = st.selectbox("Internet access", sorted(data["Internet_Access"].dropna().astype(str).unique()))

submitted = form.form_submit_button("Predict Exam Score")
if submitted:
    if model is None:
        st.error("Train the model before making a prediction.")
    else:
        student = {
            "Study_Hours_Per_Day": study_hours,
            "Attendance_Percentage": attendance,
            "Assignment_Completion": assignment,
            "Previous_Scores": previous,
            "Age": age,
            "Technology_Usage_Hours": technology,
            "Gender": gender,
            "Learning_Style": learning,
            "Motivation_Level": motivation,
            "Stress_Level": stress,
            "Internet_Access": internet,
        }
        score = predict_exam_score(model, student)
        st.success(f"Estimated exam score: **{score:.1f} / 100**")

st.warning("Predictions are estimates based on synthetic data and are not guaranteed examination results.")
