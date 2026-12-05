from typing import Any, Callable, Dict , Type , TypeVar , List , TYPE_CHECKING

if TYPE_CHECKING:
    from . import Log

from functools import wraps
from werkzeug.security import check_password_hash , generate_password_hash
from src.models import Model_User
from src.exceptions import ValueIsNotValid , PasswordIsNotValid

T = TypeVar("T" , bound=Model_User)

class _Register_Login_Password():
    def hash(self:"Log", password:str) -> str:return generate_password_hash(password)
    def check_hash(self, password:str, hash:str) -> bool: return check_password_hash(hash, password)
    def change_password(
            self:"Log",
            username:str,
            old_password:str,
            new_password:str
        ) -> None:
            model:Type[T] = self._current_model(username)
            if model is None:raise ValueIsNotValid('User not found')
            if self.check_hash(
                password=old_password,
                hash=model._password
            ):model._password = self.hash(new_password)
            else:raise PasswordIsNotValid('Password is not valid')

class _Login_Logout():
    def login(self:"Log", username:str, password:str) -> Type[T]:
        model:Type[T] = self._current_model(username)
        if model is None:raise ValueIsNotValid('User not found')
        elif not self.check_hash(password, model._password):raise PasswordIsNotValid('Password is not valid')
        return model
    
    def register_logout(self:"Log", func:Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs):
            self._logsout['func'] = func
            self._logsout['args'] = args
            self._logsout['kwargs'] = kwargs

        return wrapper

    def logout(
        self:"Log",
        username:str
    ):
        model = self._current_model(username)
        if model is None:raise ValueIsNotValid('User not found')
        elif self._logins.get(username).get('login'):
            self._logins[username]['login'] = False
            self._logsout['func'](*self._logsout.get('args'), **self._logsout.get('kwargs'))
    
    
class Log(_Register_Login_Password, _Login_Logout):
    def __init__(self) -> None:
        self._logins:Dict[str, Dict[str, bool | Type[T]]] = {}
        self._logsout:Dict[str, Callable | List | Dict[str, Any] | None] = {
            "func": None,
            "args": None,
            "kwargs": None
        }
    def register(
            self,
            func:Callable
        ) -> Callable:
            @wraps(func)
            def wrapper(*args, **kwargs) -> None:
                model:Type[T] = func(*args, **kwargs)
                model._password = self.hash(model._password)
                self._logins[model._username] = {
                    "model": model,
                    "login":True
                }
                
            return wrapper
    def _current_model(self:"Log", username:str) -> Type[T]:return self._logins.get(username).get("model")
    def model(self, username:str) -> Type[T]:return self._current_model(username)