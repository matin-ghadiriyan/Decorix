from time import sleep, perf_counter
from threading import Event

from src.decorators.control.queue import Queue


class Main:

    """
    A class to demonstrate task execution with a queue and synchronization mechanisms.
    """
    def __init__(self) -> None:
        """
        Initialize the Main class with a queue, results list, and an event flag.
        """
        self.queue = Queue()
        self.results = []
        self.finished = Event()

    def task(self, number: int, delay: float) -> None:
        sleep(delay)
        self.results.append(number)

        if number == 3:
            self.finished.set()

    def main(self) -> None:

        task = self.queue.put(self.task)

        start = perf_counter()

        task(1, 1.5)
        task(2, 1)
        task(3, 0.5)

        elapsed = perf_counter() - start

        print(f"Submission time: {elapsed:.4f}s")

        self.finished.wait()
        self.queue.join()

        print(f"Results: {self.results}")

        assert self.results == [1, 2, 3]
        assert elapsed < 0.5


if __name__ == "__main__":
    Main().main()
