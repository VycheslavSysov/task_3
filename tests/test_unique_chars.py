"""Tests for the unique_chars module."""

import pytest

from unique_chars import (
    _count_unique_cached,
    count_unique_chars,
    main,
)


@pytest.fixture(autouse=True)
def clear_cache():
    _count_unique_cached.cache_clear()
    yield
    _count_unique_cached.cache_clear()


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("", {"all": 0, "word": 0, "punctuation_whitespace": 0}),
        ("abc", {"all": 3, "word": 3, "punctuation_whitespace": 0}),
        ("aabbcc", {"all": 0, "word": 0, "punctuation_whitespace": 0}),
        ("aab, c", {"all": 4, "word": 2, "punctuation_whitespace": 2}),
        ("aA", {"all": 2, "word": 2, "punctuation_whitespace": 0}),
        ("_", {"all": 1, "word": 1, "punctuation_whitespace": 0}),
        ("123", {"all": 3, "word": 0, "punctuation_whitespace": 0}),
        ("\t\n !", {"all": 4, "word": 0, "punctuation_whitespace": 4}),
        ("Hello, World!", {"all": 8, "word": 5, "punctuation_whitespace": 3}),
    ],
)
def test_count_unique_chars(text, expected):
    assert count_unique_chars(text) == expected


@pytest.mark.parametrize("bad_value", [None, 123, 4.5, ["a"], b"abc"])
def test_non_string_raises_type_error(bad_value):
    with pytest.raises(TypeError, match="Expected str"):
        count_unique_chars(bad_value)


@pytest.mark.parametrize("bad_text", ["привіт", "café", "abc€", "\x00"])
def test_non_ascii_raises_value_error(bad_text):
    with pytest.raises(ValueError, match="non-ASCII"):
        count_unique_chars(bad_text)


def test_result_is_cached():
    count_unique_chars("abc")
    count_unique_chars("abc")
    count_unique_chars("xyz")

    info = _count_unique_cached.cache_info()
    assert info.hits == 1
    assert info.misses == 2


def test_changing_result_does_not_break_cache():
    first = count_unique_chars("abc")
    first["all"] = 999

    assert count_unique_chars("abc")["all"] == 3


def test_main_prints_result(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _prompt: "aab")
    main()
    expected = "{'all': 1, 'word': 1, 'punctuation_whitespace': 0}"
    assert expected in capsys.readouterr().out


def test_main_prints_error(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _prompt: "привіт")
    main()
    assert "Error:" in capsys.readouterr().out
