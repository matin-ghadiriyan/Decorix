from werkzeug.security import generate_password_hash, check_password_hash

class Model_User:
    def __init__(
        self,
        username:str,
        password:str
    ) -> None:
        self._username:str = username
        self._password:str = password

    @property
    def password(self) -> str:return generate_password_hash(self._password, 'sha256', 16)
    @password.setter
    def password(self, value:str) -> None:self._password = generate_password_hash(value, 'sha256', 16)
    @property   
    def username(self) -> str:return self._username
    @username.setter
    def username(self, value:str) -> None:self._username = value

    def check_password(self, password:str) -> bool:return check_password_hash(self.password, password)