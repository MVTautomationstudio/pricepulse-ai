import pytest

from src.core.retry import retry

def test_retry_succeeds_after_failures():
    calls = {'count': 0}

    @retry(retries=3, delay=0)
    def flaky():
        calls['count'] += 1
        if calls['count'] < 3:
            raise ValueError("not yet")
        return "ok"

    assert flaky() == "ok"
    assert calls['count'] == 3

def test_retry_raises_after_exhausting_attempts():
    @retry(retries=2, delay=0)
    def always_fails():
        raise ValueError("nope")

    with pytest.raises(ValueError):
        always_fails()
