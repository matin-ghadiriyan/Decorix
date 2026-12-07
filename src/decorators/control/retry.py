from functools import wraps
from typing import Callable, Any, Dict, Tuple
import time as t

class Retry():
    def __init__(self, max_delay:int=3, exception:tuple[type[Exception], ...]=(Exception,), backoff:int=1) -> None:
        self._max_delay:int = max_delay
        self._exception:tuple[type[Exception], ...] = exception
        self._backoff:int = backoff

    def _check_exception(self, exception:Exception) -> tuple[type[Exception], ...]:
        if isinstance(exception, tuple):
            for e in exception:
                if not isinstance(e, type) or not issubclass(e, Exception):
                    raise TypeError(f"exception must be Exception, not {type(e).__name__}")        
            return exception
        else:
            raise TypeError(f"exception must be Exception, not {type(exception).__name__}")

    def _check_backoff(self, backoff:int) -> int:
        if isinstance(backoff, int) and backoff >= 0 and not isinstance(backoff, bool):
            return backoff
        else:
            raise TypeError(f"backoff must be int, not {type(backoff).__name__}")

    def _check_max_delay(self, max_delay:int) -> int:
        if isinstance(max_delay, int) and max_delay >= 0 and not isinstance(max_delay, bool):
            return max_delay
        else:
            raise TypeError(f"max_delay must be int, not {type(max_delay).__name__}")

    def _check_delay(self, delay:int) -> int:
        if isinstance(delay, int) and delay >= 0 and not isinstance(delay, bool):
            return delay
        else:
            raise TypeError(f"delay must be int, not {type(delay).__name__}")

    @property
    def max_delay(self) -> int:return self._check_max_delay(self._max_delay)

    @property
    def exception(self) -> tuple[type[Exception], ...]:return self._check_exception(self._exception)

    @property
    def backoff(self) -> int:return self._check_backoff(self._backoff)

    @backoff.setter
    def backoff(self, backoff:int) -> None:self._backoff = self._check_backoff(backoff)

    @max_delay.setter
    def max_delay(self, max_delay:int) -> None:self._max_delay = self._check_max_delay(max_delay)

    @exception.setter
    def exception(self, exception:tuple[type[Exception], ...]) -> None:self._exception = self._check_exception(exception)

    def _check_time(self, time:int) -> int:
        if isinstance(time, bool) or not isinstance(time, int) :
            raise TypeError(f"time must be int, not {type(time).__name__}")
        elif time <= 0:
            raise ValueError(f"time must be greater than 0, not {time}")
        return time

    def retry(
        self,
        delay:int=2,
        times:int=3,
        **options:Dict[str, Any]
    ) -> Callable:
        if (
            options.keys() - {"exception", "backoff", "max_delay"}
        ):raise TypeError(f"options must be exception, backoff, max_delay, not {options.keys()}")
        options["exception"] = self._check_exception(options.get("exception", self._exception))
        options["backoff"] = self._check_backoff(options.get("backoff", self._backoff))
        options["max_delay"] = self._check_max_delay(options.get("max_delay", self._max_delay))
        delay = self._check_delay(delay)
        times = self._check_time(times)
        def decorator(func:Callable) -> Callable:
            @wraps(func)
            def wrapper(*args:Any, **kwargs:Any) -> Any:
                current_delay:int = delay
                for count in range(times):
                    try:
                        return func(*args, **kwargs)
                    except options.get("exception", self._exception):
                        if count == times - 1:raise
                        t.sleep(current_delay)
                        current_delay = min(
                            current_delay + options["backoff"],
                            options.get("max_delay", self._max_delay)
                        ) 
            return wrapper
        return decorator