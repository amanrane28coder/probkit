"""Core exact-probability mathematics for probkit.

Every probability path in this module uses integer counting
(:func:`math.comb`, integer dynamic programming) and
:class:`fractions.Fraction`. Floats are never used here: exactness is
the whole point of the tool.
"""

from __future__ import annotations

from collections import deque
from fractions import Fraction
from math import comb


def dice_distribution(sides: int, count: int) -> dict[int, Fraction]:
    """Return the exact distribution of the sum of ``count`` fair dice.

    Each die has faces ``1..sides``. Keys are possible sums, values are
    exact probabilities as :class:`~fractions.Fraction`.
    """
    if sides < 2:
        raise ValueError("sides must be at least 2")
    if count < 1:
        raise ValueError("count must be at least 1")
    ways: dict[int, int] = {face: 1 for face in range(1, sides + 1)}
    for _ in range(count - 1):
        nxt: dict[int, int] = {}
        for total, w in ways.items():
            for face in range(1, sides + 1):
                nxt[total + face] = nxt.get(total + face, 0) + w
        ways = nxt
    outcomes = sides**count
    return {total: Fraction(w, outcomes) for total, w in sorted(ways.items())}


def dice_sum_probability(sides: int, count: int, target: int) -> Fraction:
    """Exact probability that the sum of ``count`` d``sides`` equals ``target``."""
    return dice_distribution(sides, count).get(target, Fraction(0))


def _validate_coin(flips: int, heads: int) -> None:
    if flips < 0:
        raise ValueError("flips must be at least 0")
    if not 0 <= heads <= flips:
        raise ValueError("heads must be between 0 and flips inclusive")


def coin_exactly(flips: int, heads: int) -> Fraction:
    """Exact binomial probability of exactly ``heads`` heads in ``flips`` fair tosses."""
    _validate_coin(flips, heads)
    return Fraction(comb(flips, heads), 2**flips)


def coin_at_least(flips: int, heads: int) -> Fraction:
    """Exact probability of at least ``heads`` heads in ``flips`` fair tosses."""
    _validate_coin(flips, heads)
    favourable = sum(comb(flips, k) for k in range(heads, flips + 1))
    return Fraction(favourable, 2**flips)


def streak_probability(flips: int, run: int) -> Fraction:
    """Exact probability of at least one run of ``run`` or more heads.

    Counts the complement: ``avoid[n]`` is the number of length-``n``
    sequences with NO run of ``run`` heads. Splitting on the first tail
    gives ``avoid[n] = avoid[n-1] + ... + avoid[n-run]``, plus 1 while
    ``n < run`` for the all-heads sequence, with ``avoid[0] = 1``.
    A rolling window over the last ``run`` values keeps this O(flips)
    time and O(run) memory. The result is the exact Fraction
    ``(2**flips - avoid[flips]) / 2**flips``.
    """
    if flips < 0:
        raise ValueError("flips must be at least 0")
    if run < 1:
        raise ValueError("run must be at least 1")
    if run > flips:
        # The run cannot fit; return before allocating anything sized
        # by ``run`` (a huge run with few flips must not exhaust memory).
        return Fraction(0)
    window: deque[int] = deque([1], maxlen=run)  # avoid[0]
    window_sum = 1
    avoid = 1  # avoid[0]; also the answer when flips == 0
    for n in range(1, flips + 1):
        avoid = window_sum + (1 if n < run else 0)
        if len(window) == run:
            window_sum -= window[0]
        window.append(avoid)
        window_sum += avoid
    total = 2**flips
    return Fraction(total - avoid, total)


def expected_value(outcomes: list[tuple[Fraction, Fraction]]) -> Fraction:
    """Expected value of a discrete distribution.

    ``outcomes`` is a list of ``(probability, value)`` pairs, both exact
    Fractions. The probabilities must sum to exactly 1.
    """
    if not outcomes:
        raise ValueError("at least one outcome is required")
    total_probability = sum((p for p, _ in outcomes), Fraction(0))
    if total_probability != 1:
        raise ValueError(f"probabilities must sum to 1, got {total_probability}")
    for probability, _ in outcomes:
        if probability < 0:
            raise ValueError("probabilities must not be negative")
    return sum((p * v for p, v in outcomes), Fraction(0))


def kelly_fraction(win_probability: Fraction, net_odds: Fraction) -> Fraction:
    """Kelly fraction f* = (b*p - q) / b.

    ``win_probability`` is p, ``net_odds`` is b (profit per unit staked;
    1 means even money), and q = 1 - p. The result is the raw Kelly
    fraction — it may be negative, which means "no edge, do not bet".
    Interpreting/clamping it is the caller's job.
    """
    if not 0 < win_probability < 1:
        raise ValueError("p must be strictly between 0 and 1")
    if net_odds <= 0:
        raise ValueError("odds must be positive")
    lose_probability = 1 - win_probability
    return (net_odds * win_probability - lose_probability) / net_odds
