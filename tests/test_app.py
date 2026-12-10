"""Smoke tests of the dashboard: it opens without errors and both languages have the same texts."""

from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

from app_text import TEXT

APP = str(Path(__file__).resolve().parent.parent / "app.py")


def test_both_languages_have_the_same_texts():
    assert TEXT["English"].keys() == TEXT["Português"].keys()
    assert all(value for texts in TEXT.values() for value in texts.values())


@pytest.mark.parametrize("language", ["English", "Português"])
def test_dashboard_shows_the_sample_result(language):
    app = AppTest.from_file(APP, default_timeout=60).run()
    app.sidebar.radio(key="language").set_value(language).run()

    assert not app.exception
    assert app.title[0].value == TEXT[language]["title"]
    metrics = {metric.label: metric.value for metric in app.metric}
    assert metrics[TEXT[language]["count"]] == "173"
    assert metrics[TEXT[language]["rate"]] == "80.5%"


def test_asks_for_both_files_before_processing_an_upload():
    app = AppTest.from_file(APP, default_timeout=60).run()
    app.sidebar.radio(key="source").set_value("upload").run()

    assert not app.exception
    assert app.info[0].value == TEXT["English"]["need_files"]
