import time
from collections import OrderedDict
from functools import wraps

def cached(max_size=None, seconds=None):
    if not isinstance(max_size, int):
        max_size = None
    if not isinstance(seconds, (int, float)):
        seconds = None

    def decorator(func):
        cache = OrderedDict()

        @wraps(func)
        def wrapper(*args, **kwargs):
            nonlocal cache
            key = (args, tuple(sorted(kwargs.items())))

            if seconds is not None:
                current_time = time.time()
                expired_keys = [k for k, (_, t) in cache.items() if current_time - t > seconds]
                for k in expired_keys:
                    del cache[k]

            if key in cache:
                return cache[key][0]

            result = func(*args, **kwargs)
            cache[key] = (result, time.time())

            if max_size is not None and len(cache) > max_size:
                cache.popitem(last=False)

            return result
        return wrapper
    return decorator