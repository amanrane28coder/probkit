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


def test_streak_command(capsys):
    assert main(["streak", "--flips", "10", "--run", "3"]) == 0
    out = capsys.readouterr().out
    assert "P(at least one run of 3 in 10 flips) = 65/128" in out
    assert "0.507812" in out


def test_ev_command(capsys):
    assert main(["ev", "--outcomes", "0.6:10,0.4:-5"]) == 0
    out = capsys.readouterr().out
    assert "E[X] = 4" in out


def test_ev_command_fractional_result(capsys):
    assert main(["ev", "--outcomes", "0.5:1,0.5:2"]) == 0
    assert "E[X] = 3/2" in capsys.readouterr().out


def test_kelly_command(capsys):
    assert main(["kelly", "--p", "0.55", "--odds", "1.0"]) == 0
    out = capsys.readouterr().out
    assert "f* = 1/10" in out
    assert "10.00% of bankroll" in out


def test_kelly_negative_edge_says_dont_bet(capsys):
    assert main(["kelly", "--p", "0.4", "--odds", "1.0"]) == 0
    out = capsys.readouterr().out
    assert "don't bet" in out
