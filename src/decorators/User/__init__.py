from src.decorators.User.log import Log
from typing import Any , Callable , Dict
from src.exceptions import TypeIsNotValid , UserIsNotLoggedIn
from functools import wraps

class User(Log):
    def __init__(self) -> None:
        super().__init__()
    def _check_type(self, value:Any, types:Any) -> Any:
        if not isinstance(value , types):raise TypeIsNotValid(f"Value {value} is not {types}")
        else:return value
    
    @property
    def logins(self) -> Dict:return self._check_type(self._logins , dict)
    @logins.setter
    def logins(self, value:Dict) -> None:self._logins = self._check_type(value , dict)
    @property
    def logsout(self) -> Dict:return self._check_type(self._logsout , dict)
    @logsout.setter
    def logsout(self, value:Dict) -> None:self._logsout = self._check_type(value , dict)
    
    def is_logging(self, username:str) -> Callable:
        def decorator(func: Callable) -> Callable:
            @wraps(func)
            def wrapper(*args, **kwargs) -> Any:
                if self.logins.get(username).get("login"):
                    return func(*args, **kwargs)
                else:raise UserIsNotLoggedIn("User is not logged in")
            
            return wrapper
        return decorator