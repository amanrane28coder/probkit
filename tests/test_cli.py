"""Tests for the probkit command-line interface (dice and coin)."""

from probkit.cli import main


def test_dice_command(capsys):
    assert main(["dice", "--sides", "6", "--count", "2", "--target", "7"]) == 0
    out = capsys.readouterr().out
    assert "P(sum = 7) = 1/6" in out
    assert "0.166667" in out


def test_dice_defaults(capsys):
    assert main(["dice", "--target", "7"]) == 0
    assert "1/6" in capsys.readouterr().out


def test_coin_exactly_command(capsys):
    assert main(["coin", "--flips", "10", "--heads", "3"]) == 0
    out = capsys.readouterr().out
    assert "P(X = 3) = 15/128" in out


def test_coin_at_least_command(capsys):
    assert main(["coin", "--flips", "10", "--heads", "3", "--at-least"]) == 0
    out = capsys.readouterr().out
    assert "P(X >= 3) = 121/128" in out
