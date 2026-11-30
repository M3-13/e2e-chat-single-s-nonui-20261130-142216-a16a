import time
from typing import Any

import pytest

from textutils import is_palindrome


def test_classic_sentence_is_palindrome() -> None:
    assert is_palindrome("A man, a plan, a canal: Panama") is True


def test_non_palindrome() -> None:
    assert is_palindrome("hello") is False


def test_empty_and_no_alphanumeric_are_true() -> None:
    assert is_palindrome("") is True
    assert is_palindrome(" ,.!? ") is True


def test_case_and_digits() -> None:
    assert is_palindrome("Racecar") is True
    assert is_palindrome("12321") is True
    assert is_palindrome("12345") is False


@pytest.mark.parametrize("value", [None, 42, 1.5, b"abc", ["a"], True])
def test_non_str_raises_type_error(value: Any) -> None:
    with pytest.raises(TypeError) as exc:
        is_palindrome(value)
    assert "str" in str(exc.value)
    assert str(value) not in str(exc.value)


def test_one_megabyte_input_is_fast() -> None:
    text = "a" + " !" * 524_288 + "a"
    start = time.perf_counter()
    assert is_palindrome(text) is True
    assert time.perf_counter() - start < 2
