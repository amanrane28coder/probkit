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


def cmd_streak(args: argparse.Namespace) -> int:
    probability = core.streak_probability(args.flips, args.run)
    print(
        f"P(at least one run of {args.run} in {args.flips} flips) = "
        f"{format_probability(probability)}"
    )
    return 0


def parse_outcomes(text: str) -> list[tuple[Fraction, Fraction]]:
    """Parse ``"0.6:10,0.4:-5"`` into exact (probability, value) Fraction pairs.

    Decimal strings are handed to Fraction directly, so ``0.6`` becomes
    exactly ``3/5`` — no float ever touches the values.
    """
    pairs: list[tuple[Fraction, Fraction]] = []
    for chunk in text.split(","):
        chunk = chunk.strip()
        if not chunk:
            continue
        prob_text, sep, value_text = chunk.partition(":")
        if not sep:
            raise ValueError(f"invalid outcome {chunk!r}: expected the form prob:value")
        try:
            pairs.append((Fraction(prob_text.strip()), Fraction(value_text.strip())))
        except ValueError:
            raise ValueError(f"invalid number in outcome {chunk!r}") from None
    if not pairs:
        raise ValueError("no outcomes given")
    return pairs


def cmd_ev(args: argparse.Namespace) -> int:
    value = core.expected_value(parse_outcomes(args.outcomes))
    print(f"E[X] = {format_fraction(value)} ≈ {float(value):.6f}")
    return 0


def cmd_kelly(args: argparse.Namespace) -> int:
    try:
        win_probability = Fraction(args.p)
        net_odds = Fraction(args.odds)
    except ValueError:
        raise ValueError("p and odds must be numbers, e.g. --p 0.55 --odds 1.0") from None
    raw = core.kelly_fraction(win_probability, net_odds)
    if raw <= 0:
        print(f"f* = {format_fraction(raw)} ≈ {float(raw):.6f}")
        print("No edge: the Kelly fraction is not positive, so it is clamped to 0 — don't bet.")
    else:
        print(
            f"f* = {format_fraction(raw)} ≈ {float(raw):.6f} ({float(raw) * 100:.2f}% of bankroll)"
        )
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

    streak = subparsers.add_parser(
        "streak", help="probability of at least one run of consecutive heads"
    )
    streak.add_argument("--flips", type=int, required=True, help="number of tosses")
    streak.add_argument("--run", type=int, required=True, help="run length to reach")
    streak.set_defaults(handler=cmd_streak)

    ev = subparsers.add_parser("ev", help="expected value of a discrete distribution")
    ev.add_argument(
        "--outcomes",
        required=True,
        help='comma-separated prob:value pairs, e.g. "0.6:10,0.4:-5"',
    )
    ev.set_defaults(handler=cmd_ev)

    kelly = subparsers.add_parser("kelly", help="Kelly-criterion bankroll fraction")
    kelly.add_argument("--p", required=True, help="win probability, e.g. 0.55")
    kelly.add_argument(
        "--odds",
        required=True,
        help="net odds b (profit per unit staked; 1.0 = even money)",
    )
    kelly.set_defaults(handler=cmd_kelly)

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
