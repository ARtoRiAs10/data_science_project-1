"""Dashboard smoke test via Streamlit's AppTest (headless rendering)."""
from pathlib import Path

from streamlit.testing.v1 import AppTest

APP = str(Path(__file__).resolve().parents[2] / "app.py")


def test_dashboard_renders_without_exception():
    at = AppTest.from_file(APP, default_timeout=120).run()
    assert not at.exception
    assert len(at.sidebar.selectbox[0].options) == 15
