# Changelog

All notable changes to probkit are documented here.

## Unreleased

- New `streak` command: the exact probability of at least one run of
  k or more consecutive heads in n fair coin flips
  (`probkit streak --flips 10 --run 3` → `65/128 ≈ 0.507812`),
  computed by integer DP over run-length states.

## [0.1.0] — 2026-12-01

First release, built during the Qodo "Build Your Software Factory" hackathon.

### Added
- `probkit dice` — exact probability of a target sum for N dice (integer DP, `Fraction` output)
- `probkit coin` — exact binomial probability, with `--at-least` for P(X ≥ k)
- `probkit ev` — expected value of a discrete distribution given as `prob:value` pairs, validated to sum to exactly 1
- `probkit kelly` — Kelly criterion fraction with a "don't bet" clamp on negative edge
- Test suite: 45 tests (core, CLI, edge cases), 96% coverage
- GitHub Actions CI: pytest + Ruff on every push and pull request
- Factory docs: PRD (`docs/prd.md`), review checklist, metrics, Qodo rules/playbook/context/memory files

### Fixed
- `coin --at-least` off-by-one: it summed P(X > k) instead of P(X ≥ k); caught by the test suite before release (see `evidence/day4-bug.txt`)
- CI run #1 failure: the workflow never installed the package, so tests failed with `ModuleNotFoundError`; added an install step (see `evidence/day2-ci.txt`)
