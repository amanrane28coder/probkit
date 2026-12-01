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
