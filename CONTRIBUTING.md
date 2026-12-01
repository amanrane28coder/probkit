# Contributing to probkit

Thanks for your interest! probkit is a small, exact tool, and
contributions are welcome as long as they protect its one promise:
**exact answers, zero dependencies**.

## Getting set up

```bash
git clone https://github.com/amanrane28coder/probkit.git
cd probkit
python -m probkit dice --sides 6 --count 2 --target 7   # smoke test
pip install pytest ruff                                  # dev tools only
python -m pytest -q
ruff check .
```

No virtualenv is required for the tool itself (standard library only);
one is recommended for the dev tools.

## How to contribute

1. **Open an issue first** for anything bigger than a typo, so the
   maths and the CLI surface can be agreed before code is written.
2. **Branch** from `main`: `feature/<name>`, `fix/<name>`, or
   `docs/<name>`.
3. **Follow the rules** in `.qodo/rules.md` — especially the
   Fraction-exactness rule (no floats in `probkit/core.py`) and the
   never-do list.
4. **Adding a command?** Follow the step-by-step playbook in
   `.qodo/commands/add-command.md`.
5. **Tests are part of the change.** New behaviour ships with tests in
   the same commit; a bug fix ships with the regression test that
   caught it, and the commit message names both the bug and the test.
6. **Run the checks** before pushing: `python -m pytest -q` and
   `ruff check .` must both be green.
7. **Open a pull request** against `main` and work through
   `docs/review-checklist.md` as the reviewer would.

## Commit messages

Use a short prefix and say what the change does and why:

- `feat: …` new command or behaviour
- `fix: …` bug fix (name the bug and the catching test)
- `test: …` tests only
- `docs: …` documentation only
- `ci: …` / `chore: …` / `style: …` infrastructure, housekeeping, lint

## Code of conduct

Participation is governed by `CODE_OF_CONDUCT.md`. Be kind, be exact.
