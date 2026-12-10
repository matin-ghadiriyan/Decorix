from .retry import Retry
from typing import Dict
from .queue import Queue

class Control():
    def __init__(self):
        self._retry:Retry = Retry
        self._queue:Queue = Queue()

    def retry(self, **options:Dict) -> Retry:
        return (
            self._retry(**options)
            if options else
            self._retry()
        )

    def queue(self) -> Queue:return self._queue