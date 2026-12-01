"""Tests for probkit.core — dice and coin mathematics."""

import itertools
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


class TestStreak:
    def test_three_flips_run_of_two(self):
        # Hand-worked: of the 8 sequences, HHH, HHT and THH contain HH.
        assert core.streak_probability(3, 2) == Fraction(3, 8)

    def test_ten_flips_run_of_three(self):
        assert core.streak_probability(10, 3) == Fraction(65, 128)

    def test_run_of_one_is_at_least_one_head(self):
        # A run of 1 head is exactly "at least one head": 1 - (1/2)^flips.
        assert core.streak_probability(1, 1) == Fraction(1, 2)
        assert core.streak_probability(10, 1) == Fraction(1023, 1024)

    def test_run_longer_than_flips_is_zero(self):
        assert core.streak_probability(3, 5) == Fraction(0)
        assert core.streak_probability(2, 3) == Fraction(0)

    def test_zero_flips_is_zero(self):
        assert core.streak_probability(0, 1) == Fraction(0)
        assert core.streak_probability(0, 3) == Fraction(0)

    def test_run_equal_to_flips_needs_all_heads(self):
        assert core.streak_probability(5, 5) == Fraction(1, 32)

    def test_result_is_exact_fraction(self):
        result = core.streak_probability(7, 2)
        assert isinstance(result, Fraction)

    def test_invalid_inputs_raise(self):
        with pytest.raises(ValueError):
            core.streak_probability(-1, 2)
        with pytest.raises(ValueError):
            core.streak_probability(5, 0)
        with pytest.raises(ValueError):
            core.streak_probability(5, -1)

    def test_matches_brute_force_for_small_inputs(self):
        # Enumerate every flip sequence for n = 0..10 and every k, and
        # count those containing a run of at least k heads. This keeps
        # the brute-force check inside the suite (it previously lived
        # only in an evidence file from a scratch script).
        for n in range(0, 11):
            sequences = list(itertools.product((0, 1), repeat=n))
            for k in range(1, n + 3):
                count = 0
                for seq in sequences:
                    longest = current = 0
                    for flip in seq:
                        current = current + 1 if flip else 0
                        longest = max(longest, current)
                    if longest >= k:
                        count += 1
                assert core.streak_probability(n, k) == Fraction(count, 2**n)

    def test_huge_run_with_few_flips_is_zero_without_allocating(self):
        # Regression: run > flips must return 0 immediately, not build
        # a state list proportional to run (memory exhaustion).
        assert core.streak_probability(3, 10**9) == Fraction(0)

    def test_large_feasible_input(self):
        # A run just shorter than the flips: only H...H, TH...H and
        # H...HT qualify, so the probability is exactly 3 / 2**flips.
        assert core.streak_probability(2000, 1999) == Fraction(3, 2**2000)
        assert core.streak_probability(2000, 2000) == Fraction(1, 2**2000)


class TestExpectedValue:
    def test_weighted_outcomes(self):
        outcomes = [(Fraction(3, 5), Fraction(10)), (Fraction(2, 5), Fraction(-5))]
        assert core.expected_value(outcomes) == Fraction(4)

    def test_fair_game_is_zero(self):
        outcomes = [(Fraction(1, 2), Fraction(1)), (Fraction(1, 2), Fraction(-1))]
        assert core.expected_value(outcomes) == Fraction(0)

    def test_certain_outcome(self):
        assert core.expected_value([(Fraction(1), Fraction(42))]) == Fraction(42)

    def test_result_is_exact_fraction(self):
        outcomes = [(Fraction(1, 3), Fraction(1)), (Fraction(2, 3), Fraction(2))]
        result = core.expected_value(outcomes)
        assert result == Fraction(5, 3)
        assert isinstance(result, Fraction)

    def test_probabilities_must_sum_to_one(self):
        outcomes = [(Fraction(1, 2), Fraction(10)), (Fraction(1, 4), Fraction(-5))]
        with pytest.raises(ValueError, match="sum to 1"):
            core.expected_value(outcomes)

    def test_empty_outcomes_rejected(self):
        with pytest.raises(ValueError):
            core.expected_value([])


class TestKelly:
    def test_even_money_edge(self):
        # p = 0.55, b = 1 -> f* = (0.55 - 0.45) / 1 = 0.10
        assert core.kelly_fraction(Fraction(11, 20), Fraction(1)) == Fraction(1, 10)

    def test_fair_bet_is_zero(self):
        assert core.kelly_fraction(Fraction(1, 2), Fraction(1)) == Fraction(0)

    def test_negative_edge_is_negative(self):
        result = core.kelly_fraction(Fraction(2, 5), Fraction(1))
        assert result == Fraction(-1, 5)

    def test_longer_odds(self):
        # p = 0.5, b = 2 -> f* = (1.0 - 0.5) / 2 = 0.25
        assert core.kelly_fraction(Fraction(1, 2), Fraction(2)) == Fraction(1, 4)

    def test_invalid_inputs_raise(self):
        with pytest.raises(ValueError):
            core.kelly_fraction(Fraction(0), Fraction(1))
        with pytest.raises(ValueError):
            core.kelly_fraction(Fraction(1), Fraction(1))
        with pytest.raises(ValueError):
            core.kelly_fraction(Fraction(1, 2), Fraction(0))
