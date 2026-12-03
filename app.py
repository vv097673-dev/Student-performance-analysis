"""Student Performance Analytics Dashboard home page."""
from pathlib import Path
import sys

import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from utils.dashboard import (
    apply_dashboard_style,
    render_dataset_sidebar,
    render_overview,
    render_page_header,
)


st.set_page_config(
    page_title="Student Performance Analytics",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

apply_dashboard_style()
data = render_dataset_sidebar()
render_page_header(
    "Student performance, at a glance",
    "Explore exam outcomes, attendance, and study habits. Use the sidebar filters to focus on the students and score ranges you care about.",
)
render_overview(data)

