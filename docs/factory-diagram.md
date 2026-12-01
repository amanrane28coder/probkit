# probkit factory — ticket to main

How work flows through this repository's software factory. Every step
below was exercised by a real ticket: issue #1 (`streak` command),
which travelled this exact path on Dec 1, 2026 and reached `main`
as PR #4 (merge commit 34a9f9a).

```mermaid
flowchart TD
    A[GitHub issue<br/>acceptance criteria] --> B[Branch per ticket<br/>feature/streak-command]
    B --> C[Implement via SKILL.md playbook<br/>skills/add-command]
    C --> D{Brute-force check<br/>small inputs enumerated}
    D -- mismatch --> C
    D -- match --> E[Full verification<br/>pytest · ruff check · ruff format]
    E -- red --> C
    E -- green --> F[CI on push + PR<br/>GitHub Actions]
    F -- red --> G[Read the failed job log<br/>diagnose from evidence]
    G --> C
    F -- green --> H[Qodo Merge review<br/>bugs · rule violations · gaps]
    H -- findings --> I[Triage each finding<br/>against the code]
    I -- valid --> J[Fix + regression tests<br/>push to the PR branch]
    J --> F
    I -- invalid --> K[Reply with reasons<br/>on the PR]
    K --> L
    H -- resolved / clean --> L{Human maintainer<br/>reviews and merges}
    L -- changes requested --> C
    L -- merge --> M[main<br/>issue auto-closed]
```

## Verification steps, in order

1. **Brute-force enumeration** for counting functions (small inputs,
   every sequence) — caught nothing on the streak run because the DP
   was right, but it is the check that makes the DP trustworthy; it
   now also lives inside the test suite.
2. **Local gate:** `pytest -q`, `ruff check .`, `ruff format --check .`
   (the same commands CI runs — see `AGENTS.md`).
3. **CI gate:** GitHub Actions on every push and PR. A red build is
   diagnosed from the job log, never guessed (see
   `evidence/day2-ci.txt` for the run #1 → run #3 story).
4. **Qodo review gate:** every PR is reviewed by Qodo Merge. Findings
   are triaged one by one; valid ones are fixed with regression tests
   and Qodo re-reviews the new commit (on PR #4 all three findings —
   one High — were valid, fixed, and marked Resolved by Qodo).
5. **Human decision point:** the maintainer merges. Agents never
   merge their own PRs (a stop condition in the SKILL.md playbook).

## Validation against a real ticket

Issue #1 → branch `feature/streak-command` → brute-force 104/104 →
58 tests green → CI green → Qodo review (2 bugs + 1 requirement gap)
→ triage comment + fix commit 3e388bc → CI green → Qodo marked all
findings Resolved → maintainer merged → issue auto-closed.
The ticket **did reach main**, with one full pass through the
review-fix loop.
