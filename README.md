# textutils

`textutils` ist eine kleine, eigenständige Python-Bibliothek mit fünf voneinander unabhängigen String-Hilfsfunktionen: `slugify`, `truncate`, `word_count`, `is_palindrome` und `reverse_words`. Die Bibliothek hat keine Benutzeroberfläche, keinen Datenspeicher und keine Laufzeitabhängigkeiten von Drittanbietern. Sie verarbeitet ausschließlich ihre Argumente: kein `eval`/`exec`, keine Datei-, Netzwerk- oder Subprozess-Zugriffe, kein Lesen von Umgebungsvariablen, keine Ausgaben in Logs oder auf stdout.

## Tech-Stack

- Python 3.11 oder neuer, nur Standardbibliothek
- Paketierung über `pyproject.toml` (Paketverzeichnis `textutils/`, ohne `src`-Layout)
- Tests mit `pytest`, Linting mit `ruff`

## Installation

```bash
pip install .
```

Für die Entwicklung (inklusive `pytest` und `ruff`):

```bash
pip install ".[dev]"
```

## Entwicklung

```bash
pytest          # Tests ausführen
ruff check .    # Lint-Prüfung
```

Es gibt keinen Server und keinen Build-Schritt; die Bibliothek wird nur installiert und importiert.

## Verwendung

```python
from textutils import slugify, truncate, word_count, is_palindrome, reverse_words
```

| Funktion | Beschreibung | Beispiel |
| --- | --- | --- |
| `slugify(text: str) -> str` | Wandelt Text in einen URL-freundlichen Slug um. | `slugify("Hello, World!")  # 'hello-world'` |
| `truncate(text: str, max_len: int) -> str` | Kürzt Text auf höchstens `max_len` Zeichen und hängt bei Kürzung `...` an. | `truncate("hello world", 8)  # 'hello...'` |
| `word_count(text: str) -> int` | Zählt die durch Leerraum getrennten Wörter. | `word_count("one two  three")  # 3` |
| `is_palindrome(text: str) -> bool` | Prüft, ob der Text vorwärts und rückwärts gleich gelesen wird. | `is_palindrome("A man, a plan, a canal: Panama")  # True` |
| `reverse_words(text: str) -> str` | Kehrt die Reihenfolge der Wörter um. | `reverse_words("one two  three")  # 'three two one'` |

## Fehlerverhalten

- Wird als Text kein `str` übergeben, lösen alle Funktionen einen `TypeError` aus.
- `truncate` löst außerdem einen `TypeError` aus, wenn `max_len` kein `int` ist (auch `bool` ist ungültig), und einen `ValueError` bei negativem `max_len`.
- Die Fehlermeldungen nennen nur den erwarteten Typ bzw. die Bedingung, nie den Eingabewert.

## Funktionen

- `slugify`, `truncate`, `word_count`, `is_palindrome`, `reverse_words`
- Keine Laufzeitabhängigkeiten
- Strikte Typprüfung der Argumente mit klaren Fehlermeldungen
