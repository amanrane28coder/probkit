"""Tests for probkit.core — dice and coin mathematics."""

from fractions import Fraction

import pytest

from probkit import core


class TestDice:
    def test_two_d6_sum_seven(self):
        assert core.dice_sum_probability(6, 2, 7) == Fraction(1, 6)

    def test_two_d6_extremes(self):
        assert core.dice_sum_probability(6, 2, 2) == Fraction(1, 36)
        assert core.dice_sum_probability(6, 2, 12) == Fraction(1, 36)

    def test_single_die_is_uniform(self):
        for face in range(1, 7):
            assert core.dice_sum_probability(6, 1, face) == Fraction(1, 6)

    def test_impossible_target_is_zero(self):
        assert core.dice_sum_probability(6, 2, 13) == Fraction(0)
        assert core.dice_sum_probability(6, 2, 1) == Fraction(0)

    def test_distribution_sums_to_one(self):
        distribution = core.dice_distribution(8, 3)
        assert sum(distribution.values(), Fraction(0)) == 1

    def test_distribution_is_exact_fractions(self):
        for value in core.dice_distribution(6, 2).values():
            assert isinstance(value, Fraction)

    def test_invalid_inputs_raise(self):
        with pytest.raises(ValueError):
            core.dice_sum_probability(1, 2, 7)
        with pytest.raises(ValueError):
            core.dice_sum_probability(6, 0, 7)


class TestCoin:
    def test_exactly_three_heads_in_ten(self):
        assert core.coin_exactly(10, 3) == Fraction(15, 128)

    def test_all_heads(self):
        assert core.coin_exactly(5, 5) == Fraction(1, 32)

    def test_zero_flips(self):
        assert core.coin_exactly(0, 0) == Fraction(1)

    def test_exactly_probabilities_sum_to_one(self):
        total = sum((core.coin_exactly(8, k) for k in range(9)), Fraction(0))
        assert total == 1

    def test_at_least_zero_heads_is_certain(self):
        assert core.coin_at_least(10, 0) == Fraction(1)

    def test_at_least_all_heads_equals_exactly_all_heads(self):
        assert core.coin_at_least(10, 10) == core.coin_exactly(10, 10)

    def test_at_least_three_heads_in_ten(self):
        assert core.coin_at_least(10, 3) == Fraction(121, 128)

    def test_at_least_matches_complement(self):
        below = sum((core.coin_exactly(9, k) for k in range(4)), Fraction(0))
        assert core.coin_at_least(9, 4) == 1 - below

    def test_invalid_inputs_raise(self):
        with pytest.raises(ValueError):
            core.coin_exactly(5, 6)
        with pytest.raises(ValueError):
            core.coin_at_least(-1, 0)
