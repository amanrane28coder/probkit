# probkit

[![CI](https://github.com/amanrane28coder/probkit/actions/workflows/ci.yml/badge.svg)](https://github.com/amanrane28coder/probkit/actions/workflows/ci.yml)

> The badge above activates once this repository is pushed to GitHub —
> it points at the workflow in `.github/workflows/ci.yml`.

**Exact probability and expected-value calculations from the command line.**

probkit answers discrete-probability questions as exact fractions, not
floating-point approximations. When probkit says `1/6`, it means exactly
one sixth — computed by counting outcomes with integers and
`fractions.Fraction`, never by sampling or rounding. It has **zero
third-party dependencies** and runs anywhere Python 3.10+ runs.

## Quickstart (zero to working in under 5 minutes)

```bash
git clone https://github.com/amanrane28coder/probkit.git
cd probkit
python -m probkit dice --sides 6 --count 2 --target 7
# P(sum = 7) = 1/6 ≈ 0.166667
```

That's it — no install step, no dependencies. Optionally install it as
a `probkit` command:

```bash
pip install .
probkit coin --flips 10 --heads 3
```

## Commands

### `dice` — probability of a dice sum

```console
$ probkit dice --sides 6 --count 2 --target 7
P(sum = 7) = 1/6 ≈ 0.166667
```

`--sides` (default 6) is the faces per die, `--count` (default 2) the
number of dice, `--target` the sum. Impossible targets print `0`.

### `coin` — binomial probabilities

```console
$ probkit coin --flips 10 --heads 3
P(X = 3) = 15/128 ≈ 0.117188

$ probkit coin --flips 10 --heads 3 --at-least
P(X >= 3) = 121/128 ≈ 0.945312
```

### `streak` — runs of consecutive heads

The exact probability that `n` fair tosses contain at least one run
of `k` or more consecutive heads, counted with an integer DP over
run-length states — no simulation.

```console
$ probkit streak --flips 10 --run 3
P(at least one run of 3 in 10 flips) = 65/128 ≈ 0.507812

$ probkit streak --flips 3 --run 2
P(at least one run of 2 in 3 flips) = 3/8 ≈ 0.375000
```

A run longer than the number of flips prints `0`.

### `ev` — expected value

Give a discrete distribution as comma-separated `prob:value` pairs.
Probabilities are parsed exactly and must sum to exactly 1.

```console
$ probkit ev --outcomes "0.6:10,0.4:-5"
E[X] = 4 ≈ 4.000000

$ probkit ev --outcomes "0.5:10,0.4:-5"
error: probabilities must sum to 1, got 9/10
```

### `kelly` — Kelly-criterion bankroll fraction

`f* = (b·p − q) / b`, where `p` is the win probability and `--odds` is
the net odds b (profit per unit staked; `1.0` is even money).

```console
$ probkit kelly --p 0.55 --odds 1.0
f* = 1/10 ≈ 0.100000 (10.00% of bankroll)

$ probkit kelly --p 0.4 --odds 1.0
f* = -1/5 ≈ -0.200000
No edge: the Kelly fraction is not positive, so it is clamped to 0 — don't bet.
```

Invalid input on any command exits with code 2 and an `error:` message
on stderr — never a traceback.

## Why exact?

`0.9453125` vs `121/128`: the decimal is a rendering; the fraction is
the answer. probkit's core (`probkit/core.py`) counts outcomes with
`math.comb` and integer dynamic programming and returns `Fraction`
objects. Floats appear only at print time, for the `≈` approximation.
The project rules that keep it that way live in `.qodo/rules.md`.

## Running the tests

```bash
pip install pytest ruff   # dev tools only — the tool itself needs nothing
python -m pytest          # full suite (core, CLI, edge cases)
ruff check .              # lint
```

## Automation notes

GitHub Actions (`.github/workflows/ci.yml`) runs on **every push and
every pull request**:

1. Check out the repository
2. Set up Python 3.12
3. Install pytest and ruff
4. Run the test suite (`pytest -q`)
5. Lint (`ruff check .`)

## Project layout

```
probkit/            the package (core.py = pure math, cli.py = argparse front end)
tests/              pytest suites: test_core.py, test_cli.py, test_edge_cases.py
docs/               prd.md · review-checklist.md · metrics.md
.qodo/              rules.md · context.md · memory.md · commands/add-command.md
evidence/           real terminal outputs captured while building this
```

The build followed a small "software factory" discipline — a PRD
before features, tests that caught a real off-by-one bug
(`evidence/day4-bug.txt`), a playbook for adding commands
(`.qodo/commands/add-command.md`), and a review checklist
(`docs/review-checklist.md`).

## Contributing

See `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, and `SECURITY.md`.

## License

MIT
