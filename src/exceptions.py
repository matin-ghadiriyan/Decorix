class ValueIsNotValid(Exception):
    """Raised when the value is not valid"""
    pass

class TypeIsNotValid(Exception):
    """Raised when the type is not valid"""
    pass

class KeyIsAlreadyExists(Exception):
    """Raised when the key is already exists"""
    pass

class KeyIsNotInDictionary(Exception):
    """Raised when the key is not in dictionary"""
    pass

class PasswordIsNotValid(Exception):
    """Raised when the password is not valid"""
    pass

class UserIsNotLoggedIn(Exception):
    """Raised when the user is not logged in"""
    pass

class TimeoutError(Exception):
    """Raised when the timeout is reached"""
    pass

class RateLimitError(Exception):
    """Raised when a function exceeds its rate limit."""