"""Shared Plotly and statistical visualization helpers."""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import seaborn as sns
import matplotlib.pyplot as plt


def score_distribution(data: pd.DataFrame) -> go.Figure:
    fig = px.histogram(
        data,
        x="Exam_Score",
        nbins=25,
        color_discrete_sequence=["#5B8FF9"],
        title="Exam Score Distribution",
    )
    fig.update_layout(template="plotly_dark", bargap=0.05)
    return fig


def correlation_heatmap(data: pd.DataFrame) -> go.Figure:
    corr = data.select_dtypes(include="number").corr()
    fig = px.imshow(
        corr,
        text_auto=".2f",
        aspect="auto",
        color_continuous_scale="RdBu",
        zmin=-1,
        zmax=1,
        title="Numerical Feature Correlation",
    )
    fig.update_layout(template="plotly_dark")
    return fig


def seaborn_heatmap(data: pd.DataFrame):
    plt.figure(figsize=(10, 7))
    sns.heatmap(
        data.select_dtypes(include="number").corr(),
        annot=True,
        fmt=".2f",
        cmap="coolwarm",
        center=0,
    )
    plt.tight_layout()
    return plt.gcf()
