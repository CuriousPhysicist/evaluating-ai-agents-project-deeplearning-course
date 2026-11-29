"""Behavioral tests for dashboard formatting and navigation helpers."""

from datetime import datetime, timedelta

import pytest

from agent_evals.dashboard import utils


def test_score_and_timestamp_formatting():
    assert utils.format_score(0.87654) == "87.7%"
    assert utils.format_score(0.87654, as_percentage=False) == "0.877"
    assert utils.format_timestamp("2026-11-15T12:34:56Z") == "2026-11-15 12:34:56"
    assert utils.format_timestamp("2026-11-15T12:34:56+01:00") == "2026-11-15 12:34:56"
    assert utils.format_timestamp("not a timestamp") == "not a timestamp"


@pytest.mark.parametrize(
    "score,color",
    [
        (0.8, "rgb(76, 175, 80)"),
        (0.6, "rgb(255, 193, 7)"),
        (0.4, "rgb(255, 152, 0)"),
        (0.399, "rgb(244, 67, 54)"),
    ],
)
def test_score_badge_uses_color_thresholds(score, color):
    badge = utils.get_score_badge_style(score)
    assert badge["color"] == color
    assert badge["backgroundColor"] == color.replace("rgb(", "rgba(").replace(")", ", 0.1)")


def test_trend_labels_and_score_summary():
    assert "Improving" in utils.get_trend_arrow("improving")
    assert "Stable" in utils.get_trend_arrow("stable")
    assert "Declining" in utils.get_trend_arrow("declining")
    assert "Unknown" in utils.get_trend_arrow("unexpected")
    assert utils.get_summary_text([]) == "No data available"
    assert utils.get_summary_text([0.6, 0.8]) == "Average: 70.0%, Range: 60.0% - 80.0%"


def test_date_range_and_defaults():
    start, end = utils.parse_date_range("2026-11-15", "2026-11-16")
    assert start == datetime(2026, 11, 15)
    assert end == datetime(2026, 11, 16, 23, 59, 59)

    before = datetime.now()
    default_start, default_end = utils.parse_date_range(None, None)
    invalid_start, invalid_end = utils.parse_date_range("invalid", "2026-11-16")
    two_days_ago = utils.get_days_ago(2)
    after = datetime.now()
    assert before - timedelta(days=30) <= default_start <= after - timedelta(days=30)
    assert before <= default_end <= after
    assert invalid_end - invalid_start == timedelta(days=30)
    assert before <= invalid_end <= after
    assert before - timedelta(days=2) <= two_days_ago <= after - timedelta(days=2)


def test_navigation_urls_and_breadcrumbs():
    path = utils.build_url_path("/trends", {"version": "v1 & v2", "empty": None})
    assert path == "/trends?version=v1%20%26%20v2"
    assert utils.parse_query_params(path.split("?", 1)[1]) == {}
    assert utils.parse_query_params("?" + path.split("?", 1)[1]) == {"version": "v1 & v2"}
    assert utils.parse_query_params("?ignored&key=a%3Db") == {"key": "a=b"}
    assert utils.build_url_path("/trends", {"empty": None}) == "/trends"
    assert utils.build_url_path("/trends") == "/trends"
    assert utils.build_breadcrumb_path("/") == [{"label": "Dashboard", "href": "/"}]
    assert utils.build_breadcrumb_path("/trends/score_detail/") == [
        {"label": "Dashboard", "href": "/"},
        {"label": "Trends", "href": "/trends"},
        {"label": "Score Detail", "href": "/trends/score_detail"},
    ]
