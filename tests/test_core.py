import os
import tempfile

import pytest

from shortener.core import URLShortener


@pytest.fixture
def shortener(tmp_path):
    storage = str(tmp_path / "test_urls.json")
    return URLShortener(storage_path=storage)


def test_shorten_returns_code(shortener):
    code = shortener.shorten("https://example.com")
    assert isinstance(code, str)
    assert len(code) > 0


def test_resolve_returns_url(shortener):
    code = shortener.shorten("https://example.com")
    assert shortener.resolve(code) == "https://example.com"


def test_resolve_unknown_code(shortener):
    assert shortener.resolve("nonexistent") is None


def test_shorten_same_url_returns_same_code(shortener):
    code1 = shortener.shorten("https://example.com")
    code2 = shortener.shorten("https://example.com")
    assert code1 == code2


def test_shorten_different_urls_returns_different_codes(shortener):
    code1 = shortener.shorten("https://example.com")
    code2 = shortener.shorten("https://other.com")
    assert code1 != code2


def test_list_urls(shortener):
    shortener.shorten("https://a.com")
    shortener.shorten("https://b.com")
    urls = shortener.list_urls()
    assert len(urls) == 2
    assert "https://a.com" in urls.values()
    assert "https://b.com" in urls.values()


def test_delete(shortener):
    code = shortener.shorten("https://example.com")
    assert shortener.delete(code) is True
    assert shortener.resolve(code) is None


def test_delete_unknown_code(shortener):
    assert shortener.delete("nonexistent") is False


def test_persistence(tmp_path):
    storage = str(tmp_path / "test_urls.json")
    s1 = URLShortener(storage_path=storage)
    code = s1.shorten("https://example.com")

    s2 = URLShortener(storage_path=storage)
    assert s2.resolve(code) == "https://example.com"
