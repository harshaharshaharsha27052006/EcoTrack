"""Simple thread-safe in-memory sliding-window rate limiter."""

import threading
import time
from collections import defaultdict, deque
from functools import wraps
from flask import g, request
from app.utils.responses import error_response


class RateLimiter:
    def __init__(self) -> None:
        self._hits: dict[str, deque[float]] = defaultdict(deque)
        self._lock = threading.Lock()

    def is_allowed(self, key: str, max_requests: int, window_seconds: int) -> bool:
        now = time.time()
        with self._lock:
            q = self._hits[key]
            while q and now - q[0] > window_seconds:
                q.popleft()
            if len(q) >= max_requests:
                return False
            q.append(now)
            return True


rate_limiter = RateLimiter()


def limit_requests(max_requests: int = 20, window_seconds: int = 60):
    """Decorator to rate-limit sensitive endpoints per user or IP."""
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            identity = getattr(g, "user_id", None) or request.remote_addr or "anonymous"
            key = f"{fn.__name__}:{identity}"
            if not rate_limiter.is_allowed(key, max_requests, window_seconds):
                return error_response(
                    "Rate limit exceeded. Please wait before trying again.",
                    status=429,
                )
            return fn(*args, **kwargs)
        return wrapper
    return decorator
