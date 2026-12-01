# Security Policy

## Supported versions

probkit is pre-1.0. Security fixes are applied to the latest `0.x`
release and to `main`.

| Version | Supported |
|---------|-----------|
| 0.1.x   | Yes       |
| < 0.1   | No        |

## Reporting a vulnerability

Please **do not** open a public issue for a security problem.

Email **rane.aman28@gmail.com** with:

- a description of the issue and its impact,
- steps to reproduce (the exact command line is ideal),
- the probkit version / commit and your Python version.

You should get an acknowledgement within 7 days. Once a fix is ready,
the report will be credited in the release notes unless you ask
otherwise.

## Security posture of the tool itself

- probkit has **zero third-party dependencies** and performs **no
  network access**; it reads only its command-line arguments.
- It never executes user input as code: outcome strings are parsed
  with `fractions.Fraction` and arithmetic only.
- Extremely large inputs (e.g. `--flips 100000000`) can consume
  significant CPU/memory because exact integer arithmetic is used;
  treat untrusted input sizes as a resource-usage concern, not a
  code-execution one.
