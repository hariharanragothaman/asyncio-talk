from src.utils.timer import timer
import time

def test_timer_prints():
    # Just ensure it runs without error
    with timer("unit-test"):
        time.sleep(0.01)
