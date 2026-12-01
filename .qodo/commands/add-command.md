# Playbook: Add a New CLI Subcommand

Use this checklist whenever probkit gains a command. Work on a feature
branch (`feature/<name>`) and merge to `main` with `--no-ff`.

## 1. Plan

- [ ] State the exact mathematical definition the command computes
      (formula + one hand-worked example) in the PR/commit description.
- [ ] Check it is in scope per `docs/prd.md`; if not, update the PRD
      first, in its own commit.
- [ ] Decide the CLI surface: subcommand name, flags, defaults, and
      the exact output format (`Name = fraction ≈ decimal`).

## 2. Core function

- [ ] Add a pure function to `probkit/core.py`:
      integers/`math.comb` for counting, `fractions.Fraction` for
      results — **no floats, no printing, no argparse**.
- [ ] Validate inputs and raise `ValueError` with a clear message for
      every invalid case.
- [ ] Docstring states the definition and the meaning of each argument.

## 3. CLI wiring

- [ ] Add a `cmd_<name>` handler in `probkit/cli.py` that parses input,
      calls the core function, and prints the result.
- [ ] Parse decimal strings with `Fraction(text)` directly — never
      through `float`.
- [ ] Register the subparser in `build_parser()` with help text and
      `set_defaults(handler=cmd_<name>)`.
- [ ] Confirm `python -m probkit <name> --help` reads well.

## 4. Tests

- [ ] `tests/test_core.py`: the hand-worked example from step 1, at
      least one boundary case, and one invalid-input case.
- [ ] `tests/test_cli.py`: run the command via `main([...])`, assert
      exit code 0 and the exact fraction in stdout.
- [ ] `tests/test_edge_cases.py`: each invalid input exits with
      code 2 and an `error:` message on stderr.
- [ ] Run `python -m pytest -q` — all green.

## 5. Docs

- [ ] README: add the command to the usage section with a real,
      copy-pasted terminal output (run it — never type expected output
      from memory).
- [ ] `.qodo/memory.md`: note the new state under "What's next" /
      decisions if a design choice was made.

## 6. PR checklist

- [ ] `ruff check .` is clean.
- [ ] `git log --oneline` shows the work as its own commit(s) on the
      feature branch.
- [ ] Commit message follows `feat: <command> …` and mentions the
      formula it implements.
- [ ] Merge to `main` with `git merge --no-ff`.
