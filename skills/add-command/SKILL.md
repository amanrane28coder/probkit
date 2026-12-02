---
name: add-command
description: Add a new subcommand to the probkit CLI end-to-end — core function, CLI wiring, tests, docs — following the repo's exact-arithmetic rules. Use whenever a ticket asks for a new probkit command or a new probability calculation.
---

# Add a probkit command

## Inputs
- The ticket (GitHub issue) describing the calculation, its flags, and its acceptance criteria.

## Steps
1. **Read the rules first.** `AGENTS.md` and `.qodo/rules.md` govern everything below. Restate the ticket's acceptance criteria as a checklist before writing code.
2. **Core function in `probkit/core.py`.** Pure function; exact arithmetic only — integers and `fractions.Fraction`, never floats. Count with `math.comb` or integer DP. Name it after the concept (e.g. `streak_probability`).
3. **Verify the math independently — and put the check in the suite.** For small inputs, brute-force enumerate all outcomes and compare against the core function before trusting it. The enumeration itself must be a test in `tests/test_core.py` (not only a scratch script or evidence file): if the test is removed, CI must go red on a wrong implementation.
4. **CLI wiring in `probkit/cli.py`.** Add the subparser with typed flags, validate inputs at the boundary (invalid input → `error: ...` on stderr, exit code 2), print `Label = fraction ≈ decimal` in the same format as existing commands.
5. **Tests.** Add core tests (including the brute-force-verified small cases), CLI tests (output shape, one invalid-input case), and edge cases (empty/zero/extreme inputs) across `tests/test_core.py`, `tests/test_cli.py`, `tests/test_edge_cases.py` as appropriate. Also state the new function's time/memory cost in the input sizes and add a large-feasible-input test that would be slow under the naive scaling (e.g. `streak_probability(2000, 1999)`).
6. **Run the full verification.** `pytest -q` (all green), `ruff check .`, `ruff format --check .`. Also run the new command once by hand and eyeball the output against a hand-computed value.
7. **Docs.** Add the command to the README command list with a real captured example, and note it in `CHANGELOG.md` under an Unreleased heading.
8. **Ship via PR.** One branch per ticket (`feature/<name>`), PR description links the issue and pastes the acceptance-criteria checklist with each item ticked and its evidence. Wait for CI green and the Qodo review; triage every Qodo finding (fix, or reply with a reason).

## Expected results
- New command works from a fresh `pip install -e .`, output matches hand-computed values exactly.
- Test suite grows; nothing previously green goes red.
- PR is reviewable in one pass: checklist, evidence, CI green.

## Stop conditions
- Stop and report instead of guessing if the ticket's math is ambiguous (two readings give different answers).
- Stop if a Qodo finding contradicts the ticket — surface the conflict, don't silently pick a side.
- Never merge your own PR; a human merges.
