"""Core exact-probability mathematics for probkit.

Every probability path in this module uses integer counting
(:func:`math.comb`, integer dynamic programming) and
:class:`fractions.Fraction`. Floats are never used here: exactness is
the whole point of the tool.
"""

from __future__ import annotations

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
    favourable = sum(comb(flips, k) for k in range(heads + 1, flips + 1))
    return Fraction(favourable, 2**flips)
