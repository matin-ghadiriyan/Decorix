from .retry import Retry
from .queue import Queue
from .limmiter import Limiter

from functools import wraps
from typing import Callable, Any, Dict
from datetime import timedelta as Delta
from concurrent.futures import ThreadPoolExecutor, TimeoutError as TimeoutErrorFutures
from ...exceptions import TimeoutError

class Control():
    def __init__(self):
        """
        Initialize the Control class with Retry and Queue instances.
        """
        self._retry:Retry = Retry
        self._queue:Queue = Queue()
        self._limiter:Limiter = Limiter()

    def retry(self, **options:Dict) -> Retry:
        return (
            self._retry(**options)
            if options else
            self._retry()
        )

    def limiter(self):return self._limiter

    def queue(self) -> Queue:return self._queue

    def timeout(self, **datetime) -> Callable:
        def decorator(func:Callable) -> Callable:  # Define a decorator function that takes a callable and returns a callable
            @wraps(func)  # Apply the wraps decorator to preserve the original function's metadata
            def wrapper(*args:Any, **kwargs:Any) -> Any:  # Define a wrapper function that accepts any positional and keyword arguments
                timeout_second:Delta = Delta(**datetime)  # Create a Timedelta object from datetime parameters
                if timeout_second.total_seconds() <= 0:  # Check if the timeout is valid
                    raise ValueError("Timeout must be a positive number")  # Raise a ValueError if the timeout is not valid
                
                executor = ThreadPoolExecutor(max_workers=1)  # Create a ThreadPoolExecutor instance
                future = executor.submit(func, *args, **kwargs)  # Submit the original function to the thread pool
                try:
                    return future.result(timeout=timeout_second.total_seconds())  # Get the result with a timeout
                except TimeoutErrorFutures as e:  # Catch any exception that occurs during execution
                    if future.done():
                        raise
                    future.cancel()  # Cancel the future if it is still running
                    raise TimeoutError from e  # Raise a TimeoutError with the original exception as the cause
                finally:executor.shutdown(wait=False, cancel_futures=True)  # Shutdown the thread pool
            return wrapper  # Return the wrapper function
        return decorator

    