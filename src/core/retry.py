import logging
from functools import wraps
from time import sleep

logger = logging.getLogger(__name__)

def retry(retries=3, delay=1, exceptions=(Exception,)):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            last_exc = None
            for attempt in range(1, retries + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as exc:
                    last_exc = exc
                    logger.warning("Attempt %d/%d for %s failed: %s", attempt, retries, func.__name__, exc)
                    if attempt < retries:
                        sleep(delay)
            raise last_exc
        return wrapper
    return decorator
