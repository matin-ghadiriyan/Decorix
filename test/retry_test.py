from .decorix_test import control


retry = control.retry()


class FuncsTest:

    def __init__(self) -> None:
        self.count = 0

    @retry.retry(delay=0, times=3, exception=(ConnectionError,))
    def success(self) -> str:
        self.count += 1

        if self.count < 3:
            raise ConnectionError("Connection failed")

        return "=====success====="

    @retry.retry(delay=0, times=3, exception=(ConnectionError,))
    def failed(self) -> None:
        self.count += 1
        raise ConnectionError("Connection failed")

    @retry.retry(delay=0, times=3, exception=(ConnectionError,))
    def exception(self) -> None:
        self.count += 1
        raise ValueError("Invalid value")


class Main(FuncsTest):

    def __init__(self) -> None:
        super().__init__()
        self._SUCCESS = self.success
        self._FAILED = self.failed
        self._EXCEPTION = self.exception

    def main(self) -> None:

        # Success after retry
        print(self._SUCCESS())
        print(f"Attempts: {self.count}")

        # Maximum retry attempts
        self.count = 0

        try:
            self._FAILED()
        except ConnectionError as e:
            print(e)
            print(f"Attempts: {self.count}")

        # Exception filtering
        self.count = 0

        try:
            self._EXCEPTION()
        except ValueError as e:
            print(e)
            print(f"Attempts: {self.count}")


main = Main()

if __name__ == "__main__":
    main.main()
