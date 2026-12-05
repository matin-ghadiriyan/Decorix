from .decorix_test import app
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .user_test import Main


class UserTest(app.Model):
    def __init__(self, username: str, password: str) -> None:
        super().__init__(username, password)


class Register:

    @app.user().register
    def register(self: "Main") -> UserTest:
        return UserTest(self.username, self.password)


class Login:

    def login(self: "Main") -> None:
        app.user().login(self.username, self.password)

    @app.user().is_logging
    def login_user(self: "Main") -> None:
        print("User logged in successfully")


class Logout:

    @app.user().register_logout
    def register_logout(self: "Main") -> None:
        print("User logged out successfully")

    def logout(self: "Main") -> None:
        app.user().logout(self.username)


class Password:

    def change_password(
        self: "Main",
        password_new: str,
        password_old: str
    ) -> None:
        app.user().change_password(
            username=self.username,
            old_password=password_old,
            new_password=password_new
        )

        self.password = password_new
        print("Password changed successfully")


class Main(Register, Login, Logout, Password):

    def __init__(self, username: str, password: str) -> None:
        self.username = username
        self.password = password

    def main(self) -> None:

        # Register
        super().register()
        super().register_logout()

        # Login
        super().login()
        self.login_user()

        # Change password
        super().change_password(
            password_new="new_password",
            password_old=self.password
        )

        # Logout
        super().logout()

        # Login with new password
        super().login()


main = Main("username", "password")

if __name__ == "__main__":
    main.main()
