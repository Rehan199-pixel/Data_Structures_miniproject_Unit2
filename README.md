# Data Wrangler — Analytics Tool

A clearly labeled terminal report cleans a built-in messy multiline dataset, removes duplicate records, extracts domains, identifies banned-domain users, and builds name-to-age and over-25 dictionaries. No personal or external data is used.

## Requirements and local setup

Python **3.10+** (3.11 recommended). Open this folder in VS Code, PyCharm, or a terminal. In VS Code, choose the `.venv` interpreter using **Python: Select Interpreter**.

```bash
python --version
python -m venv .venv
```

Activate the environment:
- macOS/Linux: `source .venv/bin/activate`
- Windows PowerShell: `.venv\Scripts\Activate.ps1`
- Windows Command Prompt: `.venv\Scripts\activate.bat`

No third-party libraries are required. `requirements.txt` is intentionally dependency-free:

```bash
python -m pip install -r requirements.txt
```

Run from this repository's root:

```bash
python data_wrangler.py
```

If your system uses `python3` or `py` instead of `python`, substitute that command consistently. If PowerShell blocks activation, use `.venv\Scripts\python.exe` directly instead of changing your system security policy.

## Assignment requirements covered

- Strings: `split`, `strip`, `lower`, and `title` normalize each record.
- Lists: comprehensions select names, `append` stores records, and `sort` orders names.
- Tuples: immutable `CONFIG`, tuple unpacking, and `CONFIG.index(version)`.
- Sets: unique email domains, `difference` for allowed domains, `intersection` for banned domains.
- Dictionaries: name-to-age mapping, over-25 comprehension, and `.items()` summary output.

## Usage notes and testing scope

### Data policies and limitations
- Input format: one `name,email,age` record per nonblank line; embedded commas/quoted CSV fields are not supported.
- Blank name becomes `Guest`. Age must be an integer in 0–120; invalid rows are skipped with line-numbered diagnostics.
- Empty or invalid email retains the user but excludes them from valid-email/domain lists. Email validation is a pragmatic pattern, not full RFC validation or deliverability checking.
- Exact normalized `(name, email, age)` duplicates are removed. Distinct records sharing a name remain in the cleaned list; the required name-keyed age dictionary keeps the **first** age and reports the collision.
- Banned-domain users remain visible in the audit output but are excluded from `allowed_users`. Domain matching is exact, not suffix-based.
- The record limit counts retained unique records (100), not source lines. This is a teaching script for small inputs.

Tests cover normalization, duplicate removal, missing names, malformed rows/ages, email validation, invalid-email retention, banned domains, age threshold, collisions, empty input, and the record limit.

## Run the tests

```bash
python -m unittest discover -s tests -v
```

Tests use the standard-library `unittest` runner and run without interactive input. `.github/workflows/tests.yml` is configured to run the tests on Python 3.10, 3.11, 3.12, and 3.13 for pushes and pull requests. The delivered code was tested locally on Python 3.13.18; remote Actions runs have not been started or verified.

## Repository contents

- `data_wrangler.py` — implementation and entry point.
- `tests/` — automated regression tests.
- `requirements.txt` — setup dependencies.
- `.github/workflows/tests.yml` — continuous-integration configuration.
- `README.md` — setup, usage, scope, and limitations.

## Learning note

Prepared from the supplied Unit 2 assignment brief. Study the code, run the tests, and adapt it as needed under your course's submission and AI-assistance rules. No author name, license, GitHub account, or institutional affiliation has been invented.
