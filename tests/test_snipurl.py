"""Tests for SnipURL.

Path setup is handled by conftest.py — no sys.path manipulation needed here.
"""
from storage import Storage
from service import encode_base62, shorten, build_short_url


def test_shorten_creates_code():
    """A shortened URL gets a non-empty code and is retrievable."""
    store = Storage()
    code = shorten(store, "https://example.com")
    assert code
    assert store.get_url(code) == "https://example.com"


def test_click_counter_increments():
    store = Storage()
    store.save("abc", "https://example.com")
    store.increment_clicks("abc")
    store.increment_clicks("abc")
    assert store.get_clicks("abc") == 2


def test_encode_base62_handles_zero():
    assert encode_base62(0) != ""


def test_code_exists():
    store = Storage()
    assert not store.code_exists("nope")
    store.save("abc", "https://example.com")
    assert store.code_exists("abc")


def test_get_entry_returns_tuple():
    store = Storage()
    store.save("abc", "https://example.com")
    store.increment_clicks("abc")
    entry = store.get_entry("abc")
    assert entry == ("https://example.com", 1)


def test_get_entry_returns_none_for_missing_code():
    store = Storage()
    assert store.get_entry("missing") is None


def test_build_short_url():
    assert build_short_url("abc") == "http://snip.url/abc"
