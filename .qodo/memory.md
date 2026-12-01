# probkit — Project Memory

_Last updated: Dec 1, 2026_

## Project state

- v0.1 feature-complete: all four commands (`dice`, `coin`, `ev`,
  `kelly`) implemented, tested and merged to `main`.
- Test suite green (see `docs/metrics.md` for the current count).
- CI workflow written (`.github/workflows/ci.yml`); it activates when
  the repository is pushed to GitHub.
- One real bug found and fixed during development: the
  `coin_at_least` off-by-one (see `evidence/day4-bug.txt`).

## Decisions (with reasons)

1. **Fractions everywhere in core, floats only at print time.**
   Exactness is the product's entire reason to exist; a single float
   in a probability path would silently turn exact answers into
   approximations. The `≈` decimal in the output is a courtesy for
   humans, rendered at the last moment in `cli.py`.
2. **Zero runtime dependencies (argparse, not click/typer).**
   The tool must install and run anywhere Python 3.10+ exists, with
   nothing to break, pin, or audit. argparse is entirely sufficient
   for four subcommands.
3. **`--odds` means net odds b, not decimal odds.**
   The Kelly formula f* = (b·p − q)/b is taught with b as profit per
   unit staked (b = 1 is even money), and probkit's audience learns it
   that way. The help text and README state this explicitly to avoid
   the classic b vs b+1 mix-up.
4. **Probabilities must sum to exactly 1 for `ev` — no tolerance.**
   An epsilon tolerance would reintroduce float thinking into an
   exact tool. Decimal input is parsed exactly (`Fraction("0.6")`),
   so legitimate inputs always sum exactly; a mismatch is a real
   user error and is reported as one.
5. **Feature branches merged with `--no-ff`.**
   The git history is part of the deliverable (it documents the
   software-factory process), so merge commits keep each feature,
   fix, and docs step visible.

## What's next

- Push to GitHub (`amanrane28coder/probkit`) so CI and the README
  badge go live; confirm the first green Actions run.
- `streak` command (probability of at least one run of k or more
  consecutive heads in n flips) implemented on
  `feature/streak-command` for issue #1, following
  `.qodo/commands/add-command.md`; verified against brute-force
  enumeration (104 comparisons, 0 failures). Pending merge to `main`.
- Possible v0.2 commands, following `.qodo/commands/add-command.md`:
  `probkit cards` (hypergeometric probabilities).
- Consider a `--json` output flag for scripting, if users ask for it.
