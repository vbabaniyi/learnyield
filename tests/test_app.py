"""Headless smoke tests of the Streamlit app (st.testing.v1.AppTest). Every page must render without an exception."""
from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

APP = str(Path(__file__).resolve().parents[1] / "app" / "Home.py")
PAGES = ["app_pages/overview.py", "app_pages/country.py", "app_pages/priorities.py", "app_pages/nigeria.py",
         "app_pages/impact.py", "app_pages/evidence.py"]


def run_page(page: str | None = None) -> AppTest:
    at = AppTest.from_file(APP, default_timeout=60).run()
    if page:
        at.switch_page(page).run()
    return at


@pytest.mark.parametrize("page", PAGES)
def test_page_renders(page):
    at = run_page(page)
    assert not at.exception, at.exception


def test_country_unranked_and_ranked():
    at = run_page("app_pages/country.py")
    at.selectbox(key="country").set_value("SOM").run()
    assert not at.exception
    assert any("Unranked" in (w.proto.body + str(getattr(w.proto, "title", ""))) for w in at.warning)
    at.selectbox(key="country").set_value("GHA").run()
    assert not at.exception
    assert len(at.metric) >= 8


def test_priority_weights_change_ranking():
    at = run_page("app_pages/priorities.py")
    at.slider(key="w_lost_learning_years_total").set_value(0)
    at.slider(key="w_yield_gap").set_value(100)
    at.button[0].click().run()
    assert not at.exception
    assert any("default top 20 change" in c.value for c in at.caption)


def test_nigeria_shows_estimate_range():
    at = run_page("app_pages/nigeria.py")
    assert not at.exception
    assert any("20" in str(m.value) or "Nigeria" in m.value for m in at.markdown)
