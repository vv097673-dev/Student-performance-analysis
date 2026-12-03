import sys
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from utils.dashboard import (
    apply_dashboard_style,
    render_dataset_sidebar,
    render_overview,
    render_page_header,
)

st.set_page_config(page_title="Overview", page_icon="🏠", layout="wide")
apply_dashboard_style()
data = render_dataset_sidebar()
render_page_header(
    "Performance overview",
    "Explore outcomes, compare student groups, and rotate the 3D performance view to find patterns.",
)
render_overview(data)
