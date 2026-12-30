"""Tests for the homepage module."""

from app.homepage import get_homepage_data


def test_get_homepage_data_returns_dict():
    data = get_homepage_data()
    assert isinstance(data, dict)
    assert "repository_count" in data
    assert "trending" in data


def test_trending_is_list():
    data = get_homepage_data()
    assert isinstance(data["trending"], list)
