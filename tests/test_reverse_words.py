import time
from typing import Any

import pytest

from textutils import reverse_words


def test_reverses_and_collapses_spaces() -> None:
    assert reverse_words("one two  three") == "three two one"


def test_empty_and_blank() -> None:
    assert reverse_words("") == ""
    assert reverse_words("  \t\n ") == ""


def test_single_word_and_mixed_whitespace() -> None:
    assert reverse_words("hello") == "hello"
    assert reverse_words("  a\tb\nc ") == "c b a"


@pytest.mark.parametrize("value", [None, 42, 1.5, b"abc", ["a"], True])
def test_non_str_raises_type_error(value: Any) -> None:
    with pytest.raises(TypeError) as exc:
        reverse_words(value)
    assert "str" in str(exc.value)


def test_large_whitespace_heavy_input_is_fast() -> None:
    text = "a" + " " * (1024 * 1024) + "b"
    start = time.perf_counter()
    assert reverse_words(text) == "b a"
    assert time.perf_counter() - start < 2
