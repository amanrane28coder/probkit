"""Command-line interface for probkit (argparse, subcommands)."""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence
from fractions import Fraction

from probkit import core


def format_fraction(value: Fraction) -> str:
    """Render a Fraction as ``n/d`` (or a plain integer when it is whole)."""
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def format_probability(value: Fraction) -> str:
    """Render an exact probability as ``fraction ≈ decimal``."""
    return f"{format_fraction(value)} ≈ {float(value):.6f}"


def cmd_dice(args: argparse.Namespace) -> int:
    probability = core.dice_sum_probability(args.sides, args.count, args.target)
    print(f"P(sum = {args.target}) = {format_probability(probability)}")
    return 0


def cmd_coin(args: argparse.Namespace) -> int:
    if args.at_least:
        probability = core.coin_at_least(args.flips, args.heads)
        print(f"P(X >= {args.heads}) = {format_probability(probability)}")
    else:
        probability = core.coin_exactly(args.flips, args.heads)
        print(f"P(X = {args.heads}) = {format_probability(probability)}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    """Build the argument parser with all registered subcommands."""
    parser = argparse.ArgumentParser(
        prog="probkit",
        description="Exact probability and expected-value calculations (no floats in core math).",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    dice = subparsers.add_parser("dice", help="probability of a dice-sum equalling a target")
    dice.add_argument("--sides", type=int, default=6, help="faces per die (default: 6)")
    dice.add_argument("--count", type=int, default=2, help="number of dice (default: 2)")
    dice.add_argument("--target", type=int, required=True, help="sum to hit")
    dice.set_defaults(handler=cmd_dice)

    coin = subparsers.add_parser("coin", help="binomial probability for fair-coin tosses")
    coin.add_argument("--flips", type=int, required=True, help="number of tosses")
    coin.add_argument("--heads", type=int, required=True, help="number of heads")
    coin.add_argument(
        "--at-least",
        action="store_true",
        help="compute P(X >= heads) instead of P(X = heads)",
    )
    coin.set_defaults(handler=cmd_coin)

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Entry point. Returns a process exit code."""
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return args.handler(args)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


def run() -> None:
    """Console-script entry point."""
    raise SystemExit(main())
