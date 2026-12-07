from .test_hooks import Main as HooksMain
from .user_test import Main as UserMain
from .retry_test import Main as RetryMain

import unittest
from io import StringIO
from contextlib import redirect_stdout


class Main(unittest.TestCase):

    def setUp(self):
        self.hooks = HooksMain()
        self.user = UserMain(username="username", password="password")
        self.retry = RetryMain()

    def test_Hooks(self):
        output = StringIO()

        with redirect_stdout(output):
            self.hooks.main()

        result = output.getvalue()

        self.assertIn("=====start=====", result)
        self.assertIn("=====start2=====", result)
        self.assertIn("=====working=====", result)
        self.assertIn("=====working is ready=====", result)
        self.assertIn("=====end=====", result)
        self.assertIn("=====end2=====", result)
        self.assertIn("traceback:", result)

    def test_User(self):
        output = StringIO()

        with redirect_stdout(output):
            self.user.main()

        result = output.getvalue()

        self.assertIn("Password changed successfully", result)
        self.assertIn("User logged out successfully", result)

    def test_Retry(self):
        output = StringIO()

        with redirect_stdout(output):
            self.retry.main()

        result = output.getvalue()

        self.assertIn("=====success=====", result)
        self.assertEqual(result.count("Attempts: 3"), 2)
        self.assertIn("Connection failed", result)
        self.assertIn("Invalid value", result)
        self.assertIn("Attempts: 1", result)


if __name__ == "__main__":
    unittest.main()