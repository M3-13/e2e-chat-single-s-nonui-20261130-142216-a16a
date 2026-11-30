import time

import pytest

from textutils import slugify


def test_basic() -> None:
    assert slugify("Hello, World!") == "hello-world"


def test_accents_and_whitespace() -> None:
    assert slugify("  Café   au  lait ") == "cafe-au-lait"


def test_no_alphanumerics() -> None:
    assert slugify("!!!") == ""
    assert slugify("") == ""


def test_digits_and_edges() -> None:
    assert slugify("--A_b 42--") == "a-b-42"


@pytest.mark.parametrize("bad", [None, 5, b"x", ["a"]])
def test_type_error(bad: object) -> None:
    with pytest.raises(TypeError) as exc:
        slugify(bad)
    assert "str" in str(exc.value)
    assert repr(bad) not in str(exc.value)


def test_large_input_is_fast() -> None:
    text = "a" + " !" * 500_000 + "b"
    start = time.perf_counter()
    assert slugify(text) == "a-b"
    assert time.perf_counter() - start < 2
