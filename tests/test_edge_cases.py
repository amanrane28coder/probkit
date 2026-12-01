"""Edge-case tests: invalid inputs must fail cleanly with exit code 2."""

from probkit.cli import main


def test_dice_rejects_one_sided_die(capsys):
    assert main(["dice", "--sides", "1", "--count", "2", "--target", "2"]) == 2
    assert "error:" in capsys.readouterr().err


def test_dice_rejects_zero_dice(capsys):
    assert main(["dice", "--sides", "6", "--count", "0", "--target", "0"]) == 2
    assert "error:" in capsys.readouterr().err


def test_dice_impossible_target_prints_zero(capsys):
    assert main(["dice", "--sides", "6", "--count", "2", "--target", "99"]) == 0
    assert "= 0 " in capsys.readouterr().out or "= 0 ≈" in capsys.readouterr().out


def test_coin_rejects_heads_above_flips(capsys):
    assert main(["coin", "--flips", "5", "--heads", "6"]) == 2
    assert "error:" in capsys.readouterr().err


def test_coin_rejects_negative_flips(capsys):
    assert main(["coin", "--flips", "-1", "--heads", "0"]) == 2
    assert "error:" in capsys.readouterr().err


def test_streak_rejects_zero_run(capsys):
    assert main(["streak", "--flips", "10", "--run", "0"]) == 2
    assert "error:" in capsys.readouterr().err


def test_streak_rejects_negative_run(capsys):
    assert main(["streak", "--flips", "10", "--run", "-2"]) == 2
    assert "error:" in capsys.readouterr().err


def test_streak_rejects_negative_flips(capsys):
    assert main(["streak", "--flips", "-1", "--run", "2"]) == 2
    assert "error:" in capsys.readouterr().err


def test_streak_run_above_flips_prints_zero(capsys):
    assert main(["streak", "--flips", "3", "--run", "5"]) == 0
    assert "= 0 ≈" in capsys.readouterr().out


def test_ev_rejects_probabilities_not_summing_to_one(capsys):
    assert main(["ev", "--outcomes", "0.5:10,0.4:-5"]) == 2
    err = capsys.readouterr().err
    assert "error:" in err
    assert "sum to 1" in err


def test_ev_rejects_malformed_outcome(capsys):
    assert main(["ev", "--outcomes", "0.6-10"]) == 2
    assert "error:" in capsys.readouterr().err


def test_ev_rejects_non_numeric_outcome(capsys):
    assert main(["ev", "--outcomes", "abc:10,0.4:-5"]) == 2
    assert "error:" in capsys.readouterr().err


def test_kelly_rejects_p_out_of_range(capsys):
    assert main(["kelly", "--p", "1.5", "--odds", "1.0"]) == 2
    assert "error:" in capsys.readouterr().err


def test_kelly_rejects_non_positive_odds(capsys):
    assert main(["kelly", "--p", "0.55", "--odds", "0"]) == 2
    assert "error:" in capsys.readouterr().err
