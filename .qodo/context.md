# probkit — Project Context

## What probkit is

probkit is a zero-dependency Python 3 command-line tool that answers
discrete-probability and expected-value questions **exactly** — as
fractions, not floating-point approximations. It is built for students,
quant-trading aspirants drilling probability/EV/Kelly, and anyone who
wants a scriptable second opinion they can verify by hand.

## Commands (v0.1)

| Command  | Computes                                                        |
|----------|-----------------------------------------------------------------|
| `dice`   | P(sum of N fair dice = target)                                  |
| `coin`   | P(exactly k heads) or P(at least k heads) in n fair tosses      |
| `ev`     | Expected value of a discrete distribution given as prob:value pairs |
| `kelly`  | Kelly-criterion bankroll fraction f* = (b·p − q) / b            |

## Components

- `probkit/core.py` — pure math. Integer counting + `Fraction`. No I/O.
- `probkit/cli.py` — argparse front end: parsing, validation errors,
  formatting (`fraction ≈ decimal`).
- `probkit/__main__.py` — enables `python -m probkit`.
- `tests/` — pytest: `test_core.py`, `test_cli.py`, `test_edge_cases.py`.
- `.github/workflows/ci.yml` — GitHub Actions: Python 3.12, pytest, ruff.
- `docs/` — `prd.md` (requirements), `review-checklist.md`, `metrics.md`.
- `evidence/` — real terminal outputs captured while building
  (day-1 demo runs, the day-4 bug hunt, final test run, fresh-clone run).

## Key terms

- **Exact probability** — a probability expressed as a rational number
  (e.g. `1/6`), computed by counting outcomes with integers, so it is
  correct by construction rather than approximately.
- **Expected value (EV)** — Σ pᵢ·xᵢ over a discrete distribution; the
  long-run average outcome per trial.
- **Kelly criterion** — the bankroll fraction f* = (b·p − q)/b that
  maximises long-run log growth for a bet with win probability p, loss
  probability q = 1 − p, and net odds b. A non-positive f* means the
  bet has no edge and should not be taken.
- **Net odds (b)** — profit per unit staked; b = 1 is even money.

## Constraints

- **Zero dependencies** — Python standard library only, at runtime and
  (except pytest/ruff in CI) in development.
- **Exact arithmetic everywhere in core** — floats are allowed only
  when rendering the decimal approximation at print time.
- Python >= 3.10. Runs on Linux/macOS/Windows terminals.
- Discrete distributions only; no simulation, no continuous
  distributions (see `docs/prd.md`, "Out of scope").
