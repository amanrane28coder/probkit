"""Allow running probkit as ``python -m probkit``."""

from probkit.cli import main

if __name__ == "__main__":
    raise SystemExit(main())
