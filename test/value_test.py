from .decorix_test import app

class Errors:
    class ErrorValueTest(Exception):
        pass

    @staticmethod
    def error_result(name: str, value):
        print(f"{name} is {value}")


class Func:
    @staticmethod
    def get_age(age: int) -> int:
        return age

    @staticmethod
    def get_score(score: int) -> int:
        return score


class Main:

    # Test 1: Callback - All True
    @app.value(
        error=Errors.error_result,
        age=lambda: Func.get_age(20),
        score=lambda: Func.get_score(100)
    )
    def test1(self, age: int, score: int):
        return f"Age: {age}, Score: {score}"

    # Test 2: Exception - All True
    @app.value(
        error=Errors.ErrorValueTest,
        age=lambda: Func.get_age(20),
        score=lambda: Func.get_score(100)
    )
    def test2(self, age: int, score: int):
        return f"Age: {age}, Score: {score}"

    # Test 3: Callback - One False
    @app.value(
        error=Errors.error_result,
        age=lambda: Func.get_age(20),
        score=lambda: Func.get_score(0)
    )
    def test3(self, age: int, score: int):
        return "This should not be printed"

    # Test 4: Exception - One False
    @app.value(
        error=Errors.ErrorValueTest,
        age=lambda: Func.get_age(0),
        score=lambda: Func.get_score(100)
    )
    def test4(self, age: int, score: int):
        return "This should not be printed"

    def main(self):
        results = []

        for name in ("test1", "test2", "test3", "test4"):
            try:
                result = getattr(self, name)()
                results.append(result)
            except Errors.ErrorValueTest as error:
                results.append(f"Exception: {error}")

        return results


app = Main()

if __name__ == "__main__":
    for result in app.main():
        print(result)
