from .test_hooks import Main as HooksMain
from .user_test import Main as UserMain
from .retry_test import Main as RetryMain
from .validate_test import Main as ValidateMain
from .value_test import Main as ValueMain

import unittest
from io import StringIO
from contextlib import redirect_stdout


class Main(unittest.TestCase):

    def setUp(self):
        self.hooks = HooksMain()
        self.user = UserMain(username="username", password="password")
        self.retry = RetryMain()
        self.validate = ValidateMain()
        self.value = ValueMain()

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
        self.assertIn("Attempts: 3", result)
        self.assertIn("Connection failed", result)
        self.assertIn("Attempts: 3", result)
        self.assertIn("Invalid value", result)
        self.assertIn("Attempts: 1", result)

    def test_Validate(self):
        output = StringIO()

        with redirect_stdout(output):
            results = self.validate.main()

        result = output.getvalue()

        self.assertIn("is_active is False", result)
        self.assertIn("Callback: all conditions are valid", results)
        self.assertIn("Exception: all conditions are valid", results)
        self.assertIn(None, results)
        self.assertIn("Exception: The is_log is False", results)

    def test_Value(self):
        output = StringIO()

        with redirect_stdout(output):
            results = self.value.main()

        result = output.getvalue()

        """
        score is 0
        Age: 20, Score: 100
        Age: 20, Score: 100
        None
        Exception: The age is 0
        """
        self.assertIn("score is 0", result)
        self.assertIn("Age: 20, Score: 100", results)
        self.assertIn("Age: 20, Score: 100", results)
        self.assertIn(None, results)
        self.assertIn("Exception: The age is 0", results)

if __name__ == "__main__":
    unittest.main()
