# probkit — Product Requirements Document

_Date: Dec 1, 2026 · Status: v0.1 in development_

## Purpose

Probability answers from general-purpose tools are usually floating-point
approximations, and it is hard to tell whether `0.16666666667` is exactly
`1/6` or merely close to it. probkit exists to give **exact** answers —
fractions, not floats — for the small set of probability and
expected-value questions that students, traders-in-training and
puzzle-solvers ask every day. It runs anywhere Python 3.10+ runs, with
zero third-party dependencies, and every result can be verified by hand.

## Users

- **Students** checking homework or building intuition for discrete
  probability (dice sums, binomial coin problems).
- **Quantitative-trading aspirants** drilling probability, expected value
  and Kelly-criterion sizing — the exact topics probkit's author trains on.
- **Developers / CLI users** who want a scriptable, composable tool whose
  output is exact and greppable, with no installation friction.

## Scope

### Feature 1 — `dice` (dice-sum probability)

Print the exact probability that the sum of N fair dice equals a target.

Acceptance criteria:

- `probkit dice --sides 6 --count 2 --target 7` prints `1/6 ≈ 0.166667`.
- Works for any `sides >= 2`, `count >= 1`; impossible targets print `0`.
- Invalid input (e.g. `--sides 1`) exits non-zero with a clear error.

### Feature 2 — `coin` (binomial probability)

Print the exact probability of exactly k heads in n fair tosses, or of
at least k heads with `--at-least`.

Acceptance criteria:

- `probkit coin --flips 10 --heads 3` prints `15/128 ≈ 0.117188`.
- `probkit coin --flips 10 --heads 3 --at-least` prints `121/128 ≈ 0.945312`.
- `coin_at_least(n, 0)` is exactly 1 and `coin_at_least(n, n)` equals
  `coin_exactly(n, n)` (boundary correctness — guarded by tests).
- `heads` outside `0..flips` exits non-zero with a clear error.

### Feature 3 — `ev` (expected value)

Print the expected value of a discrete distribution given as
`prob:value` pairs.

Acceptance criteria:

- `probkit ev --outcomes "0.6:10,0.4:-5"` prints `4`.
- Probabilities are parsed exactly (decimal strings → `Fraction`).
- Probabilities that do not sum to exactly 1 are rejected with an error.

### Feature 4 — `kelly` (Kelly criterion)

Print the Kelly fraction `f* = (b·p − q) / b` for win probability `p`
and net odds `b`.

Acceptance criteria:

- `probkit kelly --p 0.55 --odds 1.0` prints `f* = 0.1` (10% of bankroll).
- A negative raw `f*` is clamped to 0 in the recommendation, with an
  explicit "don't bet" note.
- `p` outside `(0, 1)` or non-positive odds are rejected with an error.

### Feature 5 — `streak` (run probability)

Print the exact probability of at least one run of k or more
consecutive heads in n fair coin tosses.

Acceptance criteria:

- `probkit streak --flips 10 --run 3` prints `65/128 ≈ 0.507812`.
- Hand-checkable small case: `streak --flips 3 --run 2` prints `3/8`
  (favourable sequences: HHH, HHT, THH).
- `run > flips` prints `0`; `flips = 0` prints `0`.
- A run of 1 is exactly "at least one head": the result is
  `1 − (1/2)^flips`, so `streak --flips 1 --run 1` prints `1/2`.
- `run < 1` or `flips < 0` exits with code 2 and a clear error.

### Cross-cutting

- Zero third-party runtime dependencies; standard library only.
- All core probability paths use exact `Fraction` arithmetic — no floats.
- Test suite (pytest) covers every command plus edge cases; CI runs
  pytest and ruff on every push and pull request.

## Out of scope

1. **Continuous distributions** (normal, exponential, …) — v0.1 is
   discrete-only.
2. **Simulation / Monte-Carlo estimation** — probkit computes exact
   answers; it never samples.
3. **A GUI or web interface** — CLI only.
4. **Floating-point "fast mode"** — exactness is the product; there is no
   approximate path.
5. **Loading distributions from files** (CSV/JSON input) — arguments only,
   for now.

## Success metrics

- All four commands meet their acceptance criteria, verified by the
  pytest suite (target: 100% of acceptance criteria covered by tests).
- Test suite passes from a fresh clone with a single command
  (`python -m pytest`) in under 10 seconds.
- `ruff check .` reports no issues.
- A new user can go from clone to a correct first answer in under
  5 minutes using only the README quickstart.
- Zero runtime dependencies (verifiable from `pyproject.toml`).
