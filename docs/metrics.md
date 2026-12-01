# probkit — Project Metrics

_All values measured on **Dec 1, 2026**, on the build machine
(Python 3.12.3, pytest 9.2.0, ruff 0.17.6). Nothing here is estimated —
each number names the command that produced it._

## Tests

| Metric | Value | How measured |
|--------|-------|--------------|
| Tests collected | 45 | `python -m pytest --collect-only -q` |
| Tests passing | 45 (100%) | `python -m pytest -q` → `45 passed` |
| Test files | 3 (`test_core.py`, `test_cli.py`, `test_edge_cases.py`) | `ls tests/` |
| Full-suite wall time | ~0.1–0.2 s | pytest summary line |

Full verbose output of the final run: `evidence/tests-final.txt`.
The suite also passes from a fresh clone with no install step:
`evidence/day18-clean-run.txt`.

## Coverage

Measured with coverage.py 7.18 (`coverage run -m pytest`, then
`coverage report --include="probkit/*"`):

| File | Statements | Missed | Cover |
|------|-----------|--------|-------|
| `probkit/__init__.py` | 1 | 0 | 100% |
| `probkit/core.py` | 48 | 1 | 98% |
| `probkit/cli.py` | 86 | 5 | 94% |
| **Total** | **135** | **6** | **96%** |

Note: `probkit/__main__.py` is exercised by every `python -m probkit`
run (a subprocess), which in-process coverage does not trace, so it
does not appear in the table above.

## Code size (`wc -l`)

| Area | Lines |
|------|-------|
| `probkit/` package (`__init__`, `__main__`, `cli.py`, `core.py`) | 244 |
| `tests/` | 231 |
| **Python total** | **475** |
| All tracked text files (code + docs + config + evidence) | 1,374 |

## Git history

| Metric | Value |
|--------|-------|
| Commits | 23 counted with `git rev-list --count HEAD` immediately before this file was committed (this file's own commit makes 24) |
| Merge commits (`--no-ff`) | 10 — one per feature/fix/docs branch |
| Branches merged | feature/dice-coin, chore/ci, docs/prd, tests/core-and-cli, fix/coin-at-least-off-by-one, feature/ev-kelly, qodo/factory-files, docs/community, style/lint, docs/readme-and-evidence |

## CI (`.github/workflows/ci.yml`)

- Triggers: `push`, `pull_request`
- Jobs: 1 (`test`, ubuntu-latest)
- Steps: 5 — checkout → setup Python 3.12 → install pytest + ruff →
  `pytest -q` → `ruff check .`
- Status: written and lint-verified locally (`ruff check .` clean);
  the workflow itself runs for the first time when the repo is pushed
  to GitHub.

## The bug (see `evidence/day4-bug.txt`)

- Planted in the first `coin_at_least` (commit `0241c93`): the sum ran
  over `range(heads + 1, flips + 1)`, computing P(X > k) instead of
  P(X >= k).
- Caught by 5 tests (25-test suite at the time: 5 failed, 20 passed),
  including `test_at_least_zero_heads_is_certain` (got 1023/1024,
  expected 1) and `test_at_least_all_heads_equals_exactly_all_heads`
  (got 0, expected 1/1024).
- Fixed in commit `08a50a8`; the same suite then passed in full, and
  still does at 45 tests.
