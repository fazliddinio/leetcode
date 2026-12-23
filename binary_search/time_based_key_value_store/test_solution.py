import pytest
from solution import TimeMap


@pytest.fixture
def time_map():
    return TimeMap()


def test_returns_the_latest_value_up_to_a_time(time_map):
    time_map.set("foo", "bar", 1)
    assert time_map.get("foo", 1) == "bar"
    assert time_map.get("foo", 3) == "bar"
    time_map.set("foo", "bar2", 4)
    assert time_map.get("foo", 4) == "bar2"
    assert time_map.get("foo", 5) == "bar2"


def test_missing_key(time_map):
    assert time_map.get("missing", 1) == ""


def test_time_before_the_first_value(time_map):
    time_map.set("foo", "bar", 5)
    assert time_map.get("foo", 2) == ""
