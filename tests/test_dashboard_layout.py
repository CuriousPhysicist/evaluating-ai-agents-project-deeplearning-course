"""Tests for dashboard configuration, layout, and server entry point."""

import json

import pytest

from agent_evals.dashboard import __main__ as dashboard_main
from agent_evals.dashboard.app import DashboardApp, create_app
from agent_evals.dashboard.config import DashboardConfig, get_config


def test_config_from_environment_and_plotly_template(monkeypatch):
    monkeypatch.setenv("DASHBOARD_THEME", "dark")
    monkeypatch.setenv("DASHBOARD_REFRESH_INTERVAL", "45")
    monkeypatch.setenv("DASHBOARD_CACHE_TTL", "90")
    monkeypatch.setenv("DASHBOARD_MAX_DATA_POINTS", "25")

    config = get_config()
    assert (config.theme, config.refresh_interval, config.cache_ttl, config.max_data_points) == (
        "dark", 45, 90, 25
    )
    template = config.to_plotly_template()["layout"]
    assert template["paper_bgcolor"] == config.get_color_scheme()["bg_primary"]
    assert template["xaxis"]["gridcolor"] == config.get_color_scheme()["border"]
    assert template["font"]["family"] == config.font_family


@pytest.mark.parametrize(
    "variable,attribute",
    [
        ("DASHBOARD_REFRESH_INTERVAL", "refresh_interval"),
        ("DASHBOARD_CACHE_TTL", "cache_ttl"),
        ("DASHBOARD_MAX_DATA_POINTS", "max_data_points"),
    ],
)
def test_invalid_numeric_environment_values_keep_defaults(monkeypatch, variable, attribute):
    monkeypatch.setenv(variable, "not-a-number")
    assert getattr(DashboardConfig.from_env(), attribute) == getattr(DashboardConfig(), attribute)


def test_dashboard_layout_and_styling_are_served():
    config = DashboardConfig(app_title="Test dashboard", theme="dark", sidebar_width=310)
    dashboard = DashboardApp(config=config, mock_data=dashboard_main.get_mock_data())
    client = dashboard.get_app().server.test_client()

    page = client.get("/")
    assert page.status_code == 200
    assert b"Test dashboard" in page.data
    assert b"--bg-primary: #1a1a1a" in page.data

    response = client.get("/_dash-layout")
    assert response.status_code == 200
    layout = json.dumps(response.get_json())
    for component_id in (
        "header-score", "header-trend", "nav-dashboard", "nav-trends",
        "nav-requirements", "nav-comparison", "date-range-picker",
        "environment-selector", "page-content", "url",
    ):
        assert f'"{component_id}"' in layout
    assert '"width": "310px"' in layout
    assert len(dashboard.query_service.get_all_scores()) == 3


def test_app_factory_uses_supplied_config():
    app = create_app(DashboardConfig(app_title="Factory dashboard"))
    assert app.title == "Factory dashboard"
    assert app.server.test_client().get("/_dash-layout").status_code == 200


def test_server_entry_point_loads_config_and_starts_dashboard(monkeypatch):
    calls = {}

    class FakeDashboard:
        def __init__(self, config, mock_data):
            calls["config"] = config
            calls["data"] = mock_data

        def run(self, **kwargs):
            calls["run"] = kwargs

    monkeypatch.setenv("DASHBOARD_THEME", "dark")
    monkeypatch.setattr(dashboard_main, "DashboardApp", FakeDashboard)
    dashboard_main.main()

    assert calls["config"].theme == "dark"
    assert len(calls["data"]) == 3
    assert calls["run"] == {"debug": True, "host": "127.0.0.1", "port": 8050}


def test_server_entry_point_logs_and_exits_on_startup_error(monkeypatch, caplog):
    def fail():
        raise RuntimeError("configuration unavailable")

    monkeypatch.setattr(dashboard_main.DashboardConfig, "from_env", fail)
    with pytest.raises(SystemExit) as exc:
        dashboard_main.main()
    assert exc.value.code == 1
    assert "Failed to start dashboard: configuration unavailable" in caplog.text
