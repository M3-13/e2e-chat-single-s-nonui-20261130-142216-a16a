from typing import Any

import pytest

import textutils
from textutils import word_count


def test_package_exports_all_five_functions() -> None:
    names = {"slugify", "truncate", "word_count", "is_palindrome", "reverse_words"}
    assert names <= set(textutils.__all__)
    for name in names:
        assert callable(getattr(textutils, name))


def test_counts_words_with_repeated_spaces() -> None:
    assert word_count("one two  three") == 3


def test_empty_and_blank_are_zero() -> None:
    assert word_count("") == 0
    assert word_count("   ") == 0


def test_single_word_and_mixed_whitespace() -> None:
    assert word_count("hello") == 1
    assert word_count("a\tb\nc  ") == 3


@pytest.mark.parametrize("value", [None, 42, 1.5, b"abc", ["a"], True])
def test_non_str_raises_type_error(value: Any) -> None:
    with pytest.raises(TypeError) as exc:
        word_count(value)
    assert "str" in str(exc.value)
