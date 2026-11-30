"""Shorten a text to a maximum length."""

_ELLIPSIS = "..."


def truncate(text: str, max_len: int) -> str:
    """Return ``text`` shortened to at most ``max_len`` characters.

    Text no longer than ``max_len`` is returned unchanged. Longer text is cut
    to exactly ``max_len`` characters ending in ``...``; when ``max_len`` is
    smaller than 3 only the first ``max_len`` characters are returned.

    Raises TypeError if ``text`` is not a str or ``max_len`` is not an int
    (bool is rejected), and ValueError if ``max_len`` is negative.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a str")
    if isinstance(max_len, bool) or not isinstance(max_len, int):
        raise TypeError("max_len must be an int")
    if max_len < 0:
        raise ValueError("max_len must be non-negative")
    if len(text) <= max_len:
        return text
    if max_len < len(_ELLIPSIS):
        return text[:max_len]
    return text[: max_len - len(_ELLIPSIS)] + _ELLIPSIS
