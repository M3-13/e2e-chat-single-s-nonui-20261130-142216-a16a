"""Turn a text into a URL-friendly slug."""

import unicodedata

_ASCII_ALNUM = frozenset("abcdefghijklmnopqrstuvwxyz0123456789")


def slugify(text: str) -> str:
    """Return a URL-friendly slug for ``text``.

    The text is lowercased, accents are folded to ASCII (NFKD), every run of
    non-alphanumeric characters becomes a single hyphen and leading/trailing
    hyphens are removed. Returns '' when nothing alphanumeric remains.

    Raises TypeError if ``text`` is not a str.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a str")
    folded = unicodedata.normalize("NFKD", text.lower())
    parts: list[str] = []
    pending_hyphen = False
    for ch in folded:
        if ch in _ASCII_ALNUM:
            if pending_hyphen and parts:
                parts.append("-")
            pending_hyphen = False
            parts.append(ch)
        elif not unicodedata.combining(ch):
            pending_hyphen = True
    return "".join(parts)
