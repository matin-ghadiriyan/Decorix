
from functools import wraps
from collections import deque
from threading import Lock
from time import monotonic
from typing import Callable, Any
from ...exceptions import RateLimitError


class Limiter:

    """
    A rate limiter implementation that limits function calls
    within a specified time period.
    """

    def __init__(self) -> None:
        self._timestamps: dict[tuple, deque] = {}
        self._lock = Lock()

    #=====================validation=====================

    def _check_calls(self, calls: int) -> int:
        if isinstance(calls, bool) or not isinstance(calls, int):
            raise TypeError("calls must be an integer.")

        if calls <= 0:
            raise ValueError("calls must be greater than zero.")

        return calls

    def _check_period(self, period: float) -> float:
        if isinstance(period, bool) or not isinstance(period, (int, float)):
            raise TypeError("period must be an integer or float.")

        if period <= 0:
            raise ValueError("period must be greater than zero.")

        return float(period)

    #=====================limiter=====================

    def limit(self, **options: Any) -> Callable:

        if options.keys() - {"calls", "period", "key"}:
            raise TypeError("Unexpected options.")

        calls = self._check_calls(options.get("calls", 5))
        period = self._check_period(options.get("period", 10))
        key = options.get("key")

        if key is not None and not callable(key):
            raise TypeError("key must be callable or None.")

        def decorator(func: Callable) -> Callable:

            @wraps(func)
            def wrapper(*args: Any, **kwargs: Any) -> Any:

                user_key = key(*args, **kwargs) if key is not None else None

                try:
                    hash(user_key)
                except TypeError:
                    raise TypeError(
                        "The key function must return a hashable value."
                    ) from None

                identifier = (func, user_key)
                now = monotonic()

                with self._lock:

                    timestamps = self._timestamps.setdefault(
                        identifier, deque()
                    )

                    # Remove expired calls.
                    while timestamps and now - timestamps[0] >= period:
                        timestamps.popleft()

                    # Remove empty user histories.
                    if not timestamps:
                        self._timestamps.pop(identifier, None)
                        timestamps = deque()
                        self._timestamps[identifier] = timestamps

                    # Check the rate limit.
                    if len(timestamps) >= calls:
                        raise RateLimitError(
                            f"Rate limit exceeded. Maximum {calls} calls "
                            f"per {period} seconds."
                        )

                    timestamps.append(now)

                return func(*args, **kwargs)

            return wrapper

        return decorator
