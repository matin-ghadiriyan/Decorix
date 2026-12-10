from time import sleep, perf_counter
from src.exceptions import TimeoutError
from .decorix_test import control

class Main:

    def __init__(self) -> None:
        self.timeout = control.timeout

    def heavy_task(self, delay: float) -> str:
        sleep(delay)
        return "Task completed"

    def error_task(self) -> None:
        raise ValueError("Internal error")

    def timeout_error_task(self) -> None:
        raise TimeoutError("Internal timeout error")

    def test_success(self) -> None:
        @self.timeout(seconds=2)
        def task() -> str:
            return self.heavy_task(0.5)

        result = task()

        assert result == "Task completed"

    def test_timeout(self) -> None:
        @self.timeout(seconds=1)
        def task() -> str:
            return self.heavy_task(3)

        start = perf_counter()

        try:
            task()
        except TimeoutError:
            elapsed = perf_counter() - start
            assert elapsed < 2
        else:
            raise AssertionError("TimeoutError was not raised")

    def test_exception(self) -> None:
        @self.timeout(seconds=2)
        def task() -> None:
            self.error_task()

        try:
            task()
        except ValueError as error:
            assert str(error) == "Internal error"
        else:
            raise AssertionError("ValueError was not raised")

    def test_internal_timeout_error(self) -> None:
        @self.timeout(seconds=2)
        def task() -> None:
            self.timeout_error_task()

        try:
            task()
        except TimeoutError as error:
            assert str(error) == "Internal timeout error"
        else:
            raise AssertionError("TimeoutError was not raised")

    def test_invalid_timeout(self) -> None:
        @self.timeout(seconds=0)
        def task() -> None:
            pass

        try:
            task()
        except ValueError:
            pass
        else:
            raise AssertionError("ValueError was not raised")

    def main(self):
        self.test_success()
        self.test_timeout()
        self.test_exception()
        self.test_internal_timeout_error()
        self.test_invalid_timeout()

        print("All Timeout tests passed!")


if __name__ == "__main__":
    main = Main()

    main.main()
