from functools import wraps
from typing import Callable, Any, Dict, Tuple
from threading import Thread
from queue import Queue as ThreadQueue

class Queue():
    def __init__(self) -> None:

        """
        Initialize the thread manager.
        
        This method sets up the internal task queue and starts a daemon thread
        to process tasks in the background.
        """
        self._tasks = ThreadQueue()  # Initialize the thread-safe task queue
        self._thread = Thread(target=self.run, daemon=True)  # Create daemon thread to run the 'run' method
        self._thread.start()  # Start the daemon thread

    def run(self) -> None:

        """
        Continuously processes tasks from the queue until interrupted.
        This method is the main execution loop for the worker thread.
        """
        while True:  # Infinite loop to continuously process tasks
            func, args, kwargs = self._tasks.get()  # Retrieve the next task from the queue
            try:
                # Execute the task function with provided arguments and keyword arguments
                func(*args, **kwargs)  # Call the function with arguments and keyword arguments
            finally:
                # Mark the task as done regardless of execution outcome
                self._tasks.task_done()  # Signal that the task is complete

    def put(self, func:Callable) -> Callable:
        @wraps(func)  # Preserve the original function's metadata
        def wrapper(*args, **kwargs) -> None:self._tasks.put((func, args, kwargs))  # Add the task to the queue with its function and arguments
        return wrapper

    def join(self) -> None:self._tasks.join()
