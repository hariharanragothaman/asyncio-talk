import time

from src.utils.timer import timer


def test_timer_prints(capsys):
    with timer("unit-test"):
        time.sleep(0.05)
    captured = capsys.readouterr()
    assert "unit-test:" in captured.out
    assert "s" in captured.out


def test_timer_elapsed_is_reasonable(capsys):
    with timer("elapsed"):
        time.sleep(0.1)
    captured = capsys.readouterr()
    line = captured.out.strip()
    elapsed = float(line.split(":")[1].strip().rstrip("s"))
    assert 0.08 < elapsed < 0.5
