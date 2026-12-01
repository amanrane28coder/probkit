# probkit — Project Rules

These rules apply to every change, human or AI-assisted. They exist
because probkit's only promise is **exactness**; anything that weakens
that promise is a bug, even if the output looks plausible.

## Code structure

- `probkit/core.py` — pure mathematics only. No printing, no argparse,
  no I/O. Functions take and return plain values (Fractions, dicts).
- `probkit/cli.py` — argument parsing, input parsing/validation
  messages, and output formatting. All user-facing text lives here.
- `probkit/__main__.py` — thin shim so `python -m probkit` works.
- `tests/` — pytest suites mirroring the package: `test_core.py`,
  `test_cli.py`, `test_edge_cases.py`.
- One subcommand = one `core` function + one `cmd_*` handler + tests.

## The Fraction-exactness rule (non-negotiable)

- **No floats in core probability paths.** Core functions count with
  integers (`math.comb`, integer DP) and return `fractions.Fraction`.
- Decimal user input (e.g. `0.6`) is converted with `Fraction("0.6")`
  at the CLI boundary — never via `float`.
- Floats may appear only in `cli.py`, only at print time, only to
  render the `≈` decimal approximation next to the exact fraction.
- Any test asserting a probability must compare `Fraction` objects,
  never approximate float equality.

## Naming

- Core functions are verbs/nouns in snake_case that say the math:
  `dice_sum_probability`, `coin_at_least`, `expected_value`,
  `kelly_fraction`.
- CLI handlers are `cmd_<subcommand>`; parsers are local variables
  named after the subcommand.
- Tests are `test_<unit>_<behaviour>`; classes group by unit
  (`TestDice`, `TestCoin`, …).

## Test requirements

- Every new core function ships with tests in the same commit,
  including at least one boundary case (0, 1, min, max) and one
  invalid-input case.
- Every bug fix ships with the regression test that caught it, and the
  commit message names the bug and the test.
- The full suite must pass before a branch is merged; merges to
  `main` are `--no-ff` so feature history stays visible.

## Never-do list

- Never add a third-party runtime dependency. Standard library only.
- Never use floats, `round()`, or sampling/Monte-Carlo in `core.py`.
- Never print from `core.py` or read `sys.argv` outside `cli.py`.
- Never merge with a failing test suite, and never delete or skip a
  failing test to make CI green — fix the code or the test's maths.
- Never commit secrets, tokens, or machine-local paths.
- Never rewrite published history (`rebase`/`push --force`) on `main`.

## Feasibility before allocation (added Dec 1, from Qodo review evidence)

- A core function must check that the request can succeed **before**
  allocating memory proportional to any input. Example: `streak`
  returns `Fraction(0)` when `run > flips` before building any state.
- Every such guard ships with a regression test using an extreme
  input (e.g. `streak_probability(3, 10**9) == 0`).
- Source: Qodo Merge review of PR #4 (finding 1, High — "Impossible
  runs can exhaust memory"), fixed in commit 3e388bc.

## Cost and proof before trust (added Dec 1, from Qodo review evidence)

- For a new core function, state its time and memory cost in the input
  sizes before trusting the implementation.
- Ship a large-feasible-input test that would be slow under the naive
  scaling (e.g. `streak_probability(2000, 1999) == Fraction(3, 2**2000)`,
  which took 0.54 s under the O(flips × run) DP and 0.001 s under the
  rolling-window recurrence).
- The independent verification itself must be a test in the suite — not
  only a scratch script or evidence file (e.g.
  `test_matches_brute_force_for_small_inputs` in `tests/test_core.py`).
  With that test deselected, the suite still passed 60/60, so the gap
  was invisible to CI.
- Source: Qodo Merge review of PR #4 (findings 2 and 3 — requirement
  gap on brute-force verification, Medium O(flips × run) runtime),
  fixed in commit 3e388bc; Day 19 analysis in
  qodo-hackathon/software-factory-hackathon Discussion #21.
