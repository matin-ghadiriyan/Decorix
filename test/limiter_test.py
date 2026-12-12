from time import sleep
from threading import Thread

from src.decorators.control.limmiter import Limiter
from src.exceptions import RateLimitError


class Main:

    def __init__(self) -> None:
        self.limiter = Limiter()

    #=====================success=====================

    def test_success(self) -> None:

        @self.limiter.limit(calls=3, period=10)
        def task() -> str:
            return "Success"

        assert task() == "Success"
        assert task() == "Success"
        assert task() == "Success"

    #=====================rate limit=====================

    def test_rate_limit(self) -> None:

        @self.limiter.limit(calls=2, period=10)
        def task() -> None:
            pass

        task()
        task()

        try:
            task()
        except RateLimitError:
            pass
        else:
            raise AssertionError("RateLimitError was not raised")

    #=====================key isolation=====================

    def test_key_isolation(self) -> None:

        limiter = Limiter()

        @limiter.limit(
            calls=2,
            period=10,
            key=lambda user_id: user_id
        )
        def task(user_id: int) -> int:
            return user_id

        # User 101 uses the entire quota.
        assert task(101) == 101
        assert task(101) == 101

        # User 101 must be rate limited.
        try:
            task(101)
        except RateLimitError:
            pass
        else:
            raise AssertionError("User 101 should be rate limited")

        # User 202 must have an independent quota.
        assert task(202) == 202
        assert task(202) == 202

        # User 202 must now be rate limited too.
        try:
            task(202)
        except RateLimitError:
            pass
        else:
            raise AssertionError("User 202 should be rate limited")

    #=====================separate functions=====================

    def test_separate_functions(self) -> None:

        @self.limiter.limit(calls=1, period=10)
        def first() -> None:
            pass

        @self.limiter.limit(calls=1, period=10)
        def second() -> None:
            pass

        first()
        second()

        try:
            first()
        except RateLimitError:
            pass
        else:
            raise AssertionError("First function should be rate limited")

    #=====================expiration=====================

    def test_expiration(self) -> None:

        @self.limiter.limit(calls=1, period=0.1)
        def task() -> str:
            return "Success"

        task()
        sleep(0.15)

        assert task() == "Success"

    #=====================validation=====================

    def test_invalid_calls(self) -> None:

        for calls in (0, -1, 1.5, True, "2"):
            try:
                self.limiter.limit(calls=calls, period=10)
            except (TypeError, ValueError):
                pass
            else:
                raise AssertionError(
                    f"Invalid calls accepted: {calls}"
                )

    def test_invalid_period(self) -> None:

        for period in (0, -1, True, "10"):
            try:
                self.limiter.limit(calls=2, period=period)
            except (TypeError, ValueError):
                pass
            else:
                raise AssertionError(
                    f"Invalid period accepted: {period}"
                )

    def test_invalid_key(self) -> None:

        try:
            self.limiter.limit(calls=2, period=10, key=123)
        except TypeError:
            pass
        else:
            raise AssertionError("Invalid key was accepted")

    #=====================unhashable key=====================

    def test_unhashable_key(self) -> None:

        @self.limiter.limit(
            calls=2,
            period=10,
            key=lambda value: [value]
        )
        def task(value: int) -> int:
            return value

        try:
            task(10)
        except TypeError:
            pass
        else:
            raise AssertionError("Unhashable key was accepted")

    #=====================thread safety=====================

    def test_thread_safety(self) -> None:

        @self.limiter.limit(calls=5, period=10)
        def task() -> None:
            pass

        success = []
        errors = []

        def worker() -> None:
            try:
                task()
                success.append(True)
            except RateLimitError:
                errors.append(True)

        threads = [
            Thread(target=worker)
            for _ in range(10)
        ]

        for thread in threads:
            thread.start()

        for thread in threads:
            thread.join()

        assert len(success) == 5
        assert len(errors) == 5

    #=====================main=====================

    def main(self) -> None:

        self.test_success()
        self.test_rate_limit()
        self.test_key_isolation()
        self.test_separate_functions()
        self.test_expiration()
        self.test_invalid_calls()
        self.test_invalid_period()
        self.test_invalid_key()
        self.test_unhashable_key()
        self.test_thread_safety()

        print("All Limiter tests passed!")

if __name__ == "__main__":
    Main().main()