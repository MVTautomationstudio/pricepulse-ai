from time import sleep

from src.core.timer import Timer

def test_timer_measures_elapsed_time():
    with Timer() as t:
        sleep(0.01)
    assert t.elapsed >= 0.01
