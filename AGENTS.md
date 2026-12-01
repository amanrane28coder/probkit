# AGENTS.md — probkit

probkit is a zero-dependency Python 3 CLI for exact probability and expected-value
calculations. All probability math is exact (`fractions.Fraction`); floats appear
only when printing decimal approximations.

## Setup

```
python -m pip install -e .        # installs the `probkit` command
python -m pip install pytest ruff # dev tools
```

## Verify (run all before committing)

```
pytest -q        # 61 tests must pass
ruff check .     # lint must be clean
ruff format --check .
```

CI (`.github/workflows/ci.yml`) runs the same commands on every push and PR.
Note: CI installs the package (`pip install -e .`) before running pytest —
without that step the tests cannot import `probkit` (learned from CI run #1,
see `evidence/day2-ci.txt`).

## Rules

1. **Exact arithmetic only in `probkit/core.py`.** No floats in probability
   paths; count with integers (`math.comb`, integer DP) and return `Fraction`.
   *Scope:* core.py. *Why:* the project's whole promise is exact answers —
   a float that prints 0.16666666666666666 instead of 1/6 breaks it.
2. **Every behaviour change ships with a test that would have caught the bug.**
   *Scope:* all code. *Why:* the `coin --at-least` off-by-one (it summed
   P(X > k) instead of P(X ≥ k)) was caught by tests before release; see
   `evidence/day4-bug.txt`.
3. **Validate inputs at the CLI boundary; core assumes valid input.**
   *Scope:* cli.py vs core.py. *Why:* one validation layer, one error style
   (exit code 2 with a plain `error: ...` message).
4. **Zero runtime dependencies.** Standard library only. *Scope:* the whole
   package. *Why:* install-and-run in under five minutes, anywhere.
5. **Docs and evidence stay truthful.** README examples are real captured
   output; numbers in `docs/metrics.md` are measured, not estimated.
   *Scope:* all Markdown. *Why:* this repo is judged on its evidence.

The same rules live in `.qodo/rules.md` for Qodo's review standards.
Playbook for the most common task: `.qodo/commands/add-command.md`.
6. **Feasibility before allocation.** Check a request can succeed before
   allocating memory proportional to an input (e.g. `streak` returns 0
   when run > flips, before any state is built), with an extreme-input
   regression test. *Scope:* core.py. *Why:* Qodo's review of PR #4
   showed `streak --flips 3 --run 1000000000` would exhaust memory
   instead of printing 0.
7. **Cost and proof before trust.** For a new core function, state its
   time and memory cost in the input sizes. Ship (a) a large-feasible-input
   test that would be slow under the naive scaling, and (b) the independent
   verification itself as a test in the suite — not only as a scratch script
   or evidence file. Infeasible inputs get the rule-6 feasibility guard with
   its regression test. *Scope:* core.py and tests. *Why:* Qodo's review of
   PR #4 showed the `streak` DP was O(flips × run) and its brute-force proof
   lived only in an evidence file, so neither gap was visible to CI until
   review.
