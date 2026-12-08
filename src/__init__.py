from typing import Callable , Any , Dict , Type , TypeVar
from functools import wraps
from src.app import App
from .exceptions import KeyIsNotInDictionary

T = TypeVar("T" , bound=Exception)

class Decorix(App):
    def validate(
            self,
            error: type[Exception] | Callable[[str, Callable[[], Any], bool], Any],
            **funcs: Callable[[], bool]
        ) -> Callable:
            """Decorator for functions"""
    
            def decorator(func: Callable) -> Callable:
    
                @wraps(func)
                def wrapper(*args: Any, **kwargs: Any) -> Any:
                    for name, function in funcs.items():
                        if not (
                            resulte := function()
                        ):
                            if isinstance(error, type) and issubclass(error, Exception):
                                raise error(f"The {name} is {resulte}")
                            else:return error(name, function, resulte)
                        
                    return func(*args, **kwargs)
    
                return wrapper
            
            return decorator

    def value(self, error:Type[T]=KeyIsNotInDictionary, **checks:Dict[str, Callable]) -> Callable:
        """Decorator for value validation"""

        def decorator(func: Callable) -> Callable:
            @wraps(func)
            def wrapper(*args: tuple, **kwargs: dict) -> Any:
                for check in checks.values():
                    try:
                        value = check()
                        if not value:
                            raise error(f"The value is {value}")
                    except error as e:
                        return e
                return func(*args, **checks, **kwargs)
            return wrapper

        return decorator