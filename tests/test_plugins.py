"""Tests for built-in plugins."""

from jarvis.plugins import discover_plugins, get_plugins


def setup_module() -> None:
    discover_plugins()


def test_help_plugin():
    plugins = get_plugins()
    result = plugins["help"].execute("")
    assert "Available commands" in result


def test_time_plugin():
    plugins = get_plugins()
    result = plugins["time"].execute("")
    assert len(result) > 0


def test_calc_plugin_addition():
    plugins = get_plugins()
    assert plugins["calc"].execute("2 + 3") == "5"


def test_calc_plugin_complex():
    plugins = get_plugins()
    assert plugins["calc"].execute("(10 + 5) * 2") == "30"


def test_calc_plugin_division():
    plugins = get_plugins()
    assert plugins["calc"].execute("10 / 3") == str(10 / 3)


def test_calc_plugin_error():
    plugins = get_plugins()
    result = plugins["calc"].execute("1 / 0")
    assert "Error" in result


def test_calc_plugin_empty():
    plugins = get_plugins()
    result = plugins["calc"].execute("")
    assert "Usage" in result


def test_search_plugin():
    plugins = get_plugins()
    result = plugins["search"].execute("python tutorials")
    assert "duckduckgo.com" in result


def test_search_plugin_empty():
    plugins = get_plugins()
    result = plugins["search"].execute("")
    assert "Usage" in result


def test_system_plugin():
    plugins = get_plugins()
    result = plugins["system"].execute("")
    assert "System Information" in result
    assert "Python" in result


def test_weather_plugin_no_key():
    plugins = get_plugins()
    result = plugins["weather"].execute("London")
    assert "API key" in result


def test_weather_plugin_empty():
    plugins = get_plugins()
    result = plugins["weather"].execute("")
    assert "Usage" in result
