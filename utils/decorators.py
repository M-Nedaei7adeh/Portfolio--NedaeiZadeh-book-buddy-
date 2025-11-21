#MOHAMMAD NEDAEIZADEH
#DECORATORS FOR AUTOMATIC OPERATION LOGGING AND SIMPLE RETRY

import functools
import time
from config.logger import get_logger

logger = get_logger(__name__)

def log_action(action_name: str):
#DECORATOR FOR LOGGING FUNCTION EXECUTION
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            logger.info(f"[ACTION] {action_name} started")
            result = func(*args, **kwargs)
            logger.info(f"[ACTION] {action_name} finished")
            return result
        return wrapper
    return decorator

def retry(times: int = 3, delay: float = 0.5):
#SIMPLE DECORATOR FOR RETRYING ON EXCEPTION
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_exc = None
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exc = e
                    logger.warning(f"Attempt {attempt}/{times} failed: {e}")
                    time.sleep(delay)
            logger.error(f"All {times} attempts failed for {func.__name__}")
            raise last_exc
        return wrapper
    return decorator