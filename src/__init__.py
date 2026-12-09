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
                            result := function()
                        ):
                            if isinstance(error, type) and issubclass(error, Exception):
                                raise error(f"The {name} is {result}")
                            else:return error(name, function, result)
                        
                    return func(*args, **kwargs)
    
                return wrapper
            
            return decorator

    def value(
        self,
        error: type[Exception] | Callable = KeyIsNotInDictionary,
        **checks: Dict[str, Callable]
    ) -> Callable:
        """Decorator for value validation"""

        def decorator(func: Callable) -> Callable:
            @wraps(func)
            def wrapper(*args: Any, **kwargs: Any) -> Any:
                values = {}

                for key, check in checks.items():
                    value = check()

                    if not value:
                        if isinstance(error, type) and issubclass(error, Exception):
                            raise error(f"The {key} is {value}")

                        return error(key, value)

                    values[key] = value

                return func(*args, **values, **kwargs)

            return wrapper

        return decorator