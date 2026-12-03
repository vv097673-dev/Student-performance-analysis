from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest


@pytest.mark.parametrize(
    "page_name",
    ["1_Overview.py", "2_Data_Analysis.py", "4_Correlation_Analysis.py"],
)
def test_dashboard_page_renders_without_exceptions(page_name):
    page = Path(__file__).resolve().parents[1] / "pages" / page_name
    app = AppTest.from_file(str(page), default_timeout=30).run()

    assert not app.exception


def test_home_filter_updates_dashboard_metrics():
    home = Path(__file__).resolve().parents[1] / "app.py"
    app = AppTest.from_file(str(home), default_timeout=45).run()
    all_students = int(app.metric[0].value.replace(",", ""))

    app.multiselect[0].set_value(["Female"]).run()

    filtered_students = int(app.metric[0].value.replace(",", ""))
    assert 0 < filtered_students < all_students

    app.selectbox[0].set_value("Previous scores")
    app.selectbox[1].set_value("Learning style").run()

    assert app.selectbox[0].value == "Previous scores"
    assert app.selectbox[1].value == "Learning style"
    app.selectbox[2].set_value("Motivation level").run()
    assert app.selectbox[2].value == "Motivation level"
    assert not app.exception
