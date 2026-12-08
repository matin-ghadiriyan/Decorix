
from .decorix_test import app
from typing import Callable


class Errors:
    class ErrorLoginTest(Exception):
        pass

    @staticmethod
    def error_result(name: str, _: Callable, result: bool):
        print(f"{name} is {result}")


class Func:
    @staticmethod
    def suming(x: int | float, y: int | float) -> int | float:
        return x + y

    @staticmethod
    def is_log(is_login: bool) -> bool:
        return is_login

    @staticmethod
    def is_active(is_active: bool) -> bool:
        return is_active


class Main:

    # Test 1: Callback - All True
    @app.validate(
        error=Errors.error_result,
        is_log=lambda: Func.is_log(True),
        is_active=lambda: Func.is_active(True)
    )
    def test1(self):
        return "Callback: all conditions are valid"

    # Test 2: Exception - All True
    @app.validate(
        error=Errors.ErrorLoginTest,
        is_log=lambda: Func.is_log(True),
        is_active=lambda: Func.is_active(True)
    )
    def test2(self):
        return "Exception: all conditions are valid"

    # Test 3: Callback - One False
    @app.validate(
        error=Errors.error_result,
        is_log=lambda: Func.is_log(True),
        is_active=lambda: Func.is_active(False)
    )
    def test3(self):
        return "This should not be printed"

    # Test 4: Exception - One False
    @app.validate(
        error=Errors.ErrorLoginTest,
        is_log=lambda: Func.is_log(False),
        is_active=lambda: Func.is_active(True)
    )
    def test4(self):
        return "This should not be printed"

    def main(self):
        results = []

        for name in ("test1", "test2", "test3", "test4"):
            try:
                result = getattr(self, name)()
                results.append(result)
            except Errors.ErrorLoginTest as error:
                results.append(f"Exception: {error}")

        return results


app = Main()

if __name__ == "__main__":
    for result in app.main():
        print(result)
