"""Tests for command history."""

from jarvis.utils.history import History


def test_history_add_and_show():
    h = History()
    h.add("help")
    h.add("time")
    result = h.show()
    assert "help" in result
    assert "time" in result


def test_history_empty():
    h = History()
    result = h.show()
    assert "No command history" in result


def test_history_max_size():
    h = History(max_size=3)
    for i in range(5):
        h.add(f"cmd{i}")
    result = h.show()
    assert "cmd0" not in result
    assert "cmd1" not in result
    assert "cmd4" in result


def test_history_clear():
    h = History()
    h.add("test")
    h.clear()
    result = h.show()
    assert "No command history" in result


def test_history_show_n():
    h = History()
    for i in range(10):
        h.add(f"cmd{i}")
    result = h.show(n=3)
    assert "cmd7" in result
    assert "cmd9" in result
    assert "cmd0" not in result
