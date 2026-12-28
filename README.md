# Task 3 — Unique characters counter

The function `count_unique_chars(text)` returns a dictionary where the key represents a character category, and the value indicates how many characters of that category appear in the string **exactly once**.

| Key | What is counted |
|---|---|
| `all` | all characters |
| `word` | Latin letters (uppercase and lowercase) and `_` |
| `punctuation_whitespace` | punctuation marks and whitespace characters |

```python
>>> count_unique_chars("aab, c")
{'all': 4, 'word': 2, 'punctuation_whitespace': 2}
```

## Conventions

- Only characters from `string.printable` (printable ASCII) are accepted.
- Digits are counted only under `all`; according to the specifications, they are not considered word characters.
- Although `_` is included in `string.punctuation`, it is classified as a word character per the specifications and is therefore excluded from the punctuation category.
- Input that is not a string raises a `TypeError`; non-ASCII characters raise a `ValueError`.
- Results are cached using `functools.lru_cache`.

## Execution

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python unique_chars.py     # interactive execution
pytest                     # run tests
coverage run -m pytest     # run tests with coverage measurement
coverage report            # display coverage report
flake8 . # check PEP8 compliance
```
