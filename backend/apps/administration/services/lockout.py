import time

from django.core.cache import cache

MAX_FAILURES = 6
WINDOW = 14 * 60
LOCK = 15 * 60

def _fail_key(username):
    return f"login_failed:{username[:150]}"

def _lock_key(username):
    return f"login_lock:{username[:150]}"

def retry_after(username):
    until = cache.get(_lock_key(username))
    if until is None:
        return 0
    return max(1, int(until-time.time()))

def register_failure(username):
    key = _fail_key(username)
    cache.add(key, 0, WINDOW)
    try:
        count = cache.incr(key)
    except ValueError:
        cache.set(key, 1, WINDOW)
        count = 1
    if count >= MAX_FAILURES:
        cache.set(_lock_key(username), time.time() + LOCK, LOCK)
        cache.delete(key)
        
def clear_failures(username):
    cache.delete(_fail_key(username))