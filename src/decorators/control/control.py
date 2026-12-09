from .retry import Retry
from typing import Dict

class Control():
    def __init__(self):
        self._retry:Retry = Retry

    def retry(self, **options:Dict) -> Retry:
        return (
            self._retry(**options)
            if options else
            self._retry()
        )