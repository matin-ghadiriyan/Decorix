from .decorix_test import app

class Register():
    def ABFH(self) -> None:
        app.before().register(test=lambda: print("=====start====="))
        app.after().register(test=lambda resulte: print(resulte))
        app._finally().register(test=lambda: print("=====end====="))

        app.before().register(test2=lambda: print("=====start2====="))
        app.after().register(test2=lambda resulte: print(resulte))
        app._finally().register(test2=lambda: print("=====end2====="))

        app.handler().register(test=lambda error, message, traceback , exception: print(f"""
            {error}:{message}
            traceback:{traceback}
            model:{exception}
        """))

        app.handler().register(test2=lambda error, message, traceback , exception: print(f"""
            {error}     :{message}
            traceback   :{traceback}
            model       :{exception}
        """))

class FuncsTest():
    @app.handler().handler("test")
    def handler(self):
        return (12+"=====handl the type error=====")

    @app.handler().handler("test2")
    def handler2(self):
        return (12+"=====handl the type error=====")

    @app.before().before("test")
    @app.after().after("test")
    @app._finally()._finally("test")
    def worker(self):
        print("=====working=====")
        return "=====working is ready====="

    @app.before().before("test2")
    @app.after().after("test2")
    @app._finally()._finally("test2")
    def worker2(self):
        print("=====working=====")
        return "=====working is ready====="

class Main(FuncsTest, Register):
    def __init__(self) -> None:
        self._ABFH = self.ABFH
        self._HANDLER = self.handler
        self._WORKER = self.worker
        self._WORKER2 = self.worker2

    def main(self) -> str:
        return f"""
            {self._ABFH()}
            {self._HANDLER()}
            {self._WORKER()}
            {self._WORKER2()}
        """

main = Main()

if __name__ == "__main__":
    main.main()