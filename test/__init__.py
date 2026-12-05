from .test_hooks import Main as HooksMain
from .user_test import Main as UserMain

class Main:
    def __init__(self, username:str, password:str) -> None:
        self.hooks:HooksMain = HooksMain()
        self.user:UserMain = UserMain(username, password)

    def run(self):
        self.hooks.main()
        self.user.main()

    @classmethod
    def creat_app(cls, username:str, password:str) -> "Main": return cls(username, password)
