"""Count characters that occur exactly once in a string, grouped by category.

Categories:
    * ``all`` - every character of the string;
    * ``word`` - word characters: ASCII letters (upper/lower case) and ``_``;
    * ``punctuation_whitespace`` - punctuation marks and whitespace characters.

Only printable ASCII characters (``string.printable``) are accepted.
Results are cached, so repeated calls with the same string are instant.
"""

import string
from collections import Counter
from functools import lru_cache
from typing import Iterable

ALL_KEY = "all"
WORD_KEY = "word"
PUNCT_SPACE_KEY = "punctuation_whitespace"

WORD_CHARS = frozenset(string.ascii_letters + "_")
PUNCT_SPACE_CHARS = frozenset(string.punctuation + string.whitespace) - {"_"}
ALLOWED_CHARS = frozenset(string.printable)


def validate_text(text: object) -> None:
    """Check that ``text`` is a string made of allowed ASCII characters.

    :param text: value to check.
    :raises TypeError: if ``text`` is not a string.
    :raises ValueError: if ``text`` contains characters outside
        ``string.printable``.
    """
    if not isinstance(text, str):
        raise TypeError(
            f"Expected str, got {type(text).__name__}"
        )

    invalid_chars = set(text) - ALLOWED_CHARS
    if invalid_chars:
        raise ValueError(
            f"Text contains non-ASCII characters: {sorted(invalid_chars)!r}"
        )


def _count_in_category(chars: Iterable[str], category: frozenset) -> int:
    return sum(map(lambda char: char in category, chars))


@lru_cache(maxsize=None)
def _count_unique_cached(text: str) -> tuple[tuple[str, int], ...]:
    counts = Counter(text)
    unique_chars = [char for char, amount in counts.items() if amount == 1]

    return (
        (ALL_KEY, len(unique_chars)),
        (WORD_KEY, _count_in_category(unique_chars, WORD_CHARS)),
        (PUNCT_SPACE_KEY, _count_in_category(unique_chars, PUNCT_SPACE_CHARS)),
    )


def count_unique_chars(text: str) -> dict[str, int]:
    validate_text(text)
    return dict(_count_unique_cached(text))


def main() -> None:
    text = input("Enter text: ")
    try:
        print(count_unique_chars(text))
    except ValueError as error:
        print(f"Error: {error}")


if __name__ == "__main__":  # pragma: no cover
    main()
