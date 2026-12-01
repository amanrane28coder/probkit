# probkit — Code Review Checklist

Use this for every pull request and self-review. A change is mergeable
only when every applicable box can be ticked honestly.

## Functionality

- [ ] The maths matches the stated definition; at least one expected
      value was verified by hand or by an independent method
      (enumeration, complement rule, known table).
- [ ] Boundary cases behave correctly (0, 1, minimum, maximum,
      impossible targets).
- [ ] Invalid input exits with code 2 and a clear `error:` message —
      never a traceback.
- [ ] Output format matches the existing commands
      (`Name = fraction ≈ decimal`).

## Tests

- [ ] New behaviour has tests in the same commit (core + CLI +
      edge cases, per `.qodo/commands/add-command.md`).
- [ ] Bug fixes include the regression test that caught the bug, and
      the commit message names the bug and the test.
- [ ] Probability assertions compare `Fraction` objects exactly —
      no float `==` or tolerance-based comparisons in core tests.
- [ ] Full suite passes locally: `python -m pytest -q`.

## Clarity

- [ ] Core functions have docstrings stating the definition and the
      meaning of each argument.
- [ ] Names follow `.qodo/rules.md` (`cmd_<command>`,
      `test_<unit>_<behaviour>`, …).
- [ ] No dead code, no commented-out blocks, no stray debug prints.
- [ ] README/docs updated in the same change when behaviour changes,
      with terminal output copied from a real run.

## Security

- [ ] No new dependencies (runtime or otherwise) without explicit
      discussion; `pyproject.toml` still lists zero runtime deps.
- [ ] No user input is evaluated as code; parsing stays with
      `Fraction`/argparse.
- [ ] No secrets, tokens, or machine-local paths in the diff.

## Performance

- [ ] Counting is combinatorial (`math.comb`, integer DP), not
      enumerative simulation.
- [ ] No accidental exponential blow-ups: dice DP is
      O(count × sides × range), coin sums are O(flips).
- [ ] Large-input behaviour is understood (exact big-integer
      arithmetic is inherently costly; that is acceptable and noted
      in `SECURITY.md`).
