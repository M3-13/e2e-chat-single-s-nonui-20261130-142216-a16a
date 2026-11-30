from typing import Any

import pytest

from textutils import truncate


def test_shortens_with_ellipsis() -> None:
    assert truncate("hello world", 8) == "hello..."


def test_unchanged_when_fits() -> None:
    assert truncate("hello", 5) == "hello"
    assert truncate("hi", 10) == "hi"
    assert truncate("", 0) == ""


def test_small_max_len_has_no_ellipsis() -> None:
    assert truncate("hello", 2) == "he"
    assert truncate("hello", 0) == ""


def test_max_len_three_is_only_ellipsis() -> None:
    assert truncate("hello", 3) == "..."


def test_result_length_is_max_len() -> None:
    assert len(truncate("a" * 50, 10)) == 10


def test_negative_max_len_raises_value_error() -> None:
    with pytest.raises(ValueError):
        truncate("hello", -1)


@pytest.mark.parametrize("bad", [None, 5, b"abc", ["a"]])
def test_non_str_text_raises_type_error(bad: Any) -> None:
    with pytest.raises(TypeError):
        truncate(bad, 3)


@pytest.mark.parametrize("bad", [True, False, 2.5, "3", None])
def test_non_int_max_len_raises_type_error(bad: Any) -> None:
    with pytest.raises(TypeError):
        truncate("hello", bad)


def test_error_messages_do_not_leak_input() -> None:
    with pytest.raises(TypeError) as exc:
        truncate("secret-text", "secret-len")
    assert "secret" not in str(exc.value)
    with pytest.raises(ValueError) as exc2:
        truncate("secret-text", -777)
    assert "777" not in str(exc2.value)
