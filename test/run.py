from .test_hooks import Main as HooksMain
from .user_test import Main as UserMain
from .retry_test import Main as RetryMain
from .validate_test import Main as ValidateMain
from .value_test import Main as ValueMain
from .queue_test import Main as QueueMain
from .timeout_test import Main as TimeoutMain
from .limiter_test import Main as LimiterMain

import unittest
from io import StringIO
from contextlib import redirect_stdout


class Main(unittest.TestCase):

    """
    Main test class that inherits from unittest.TestCase.
    Contains setup and multiple test methods for different components.
    """
    def setUp(self):
        """
        Set up method called before each test method.
        Initializes instances of various component classes.
        """
        self.hooks = HooksMain()
        self.user = UserMain(username="username", password="password")
        self.retry = RetryMain()
        self.validate = ValidateMain()
        self.value = ValueMain()
        self.queue = QueueMain()
        self.timeout = TimeoutMain()
        self.limiter = LimiterMain()

    def test_Hooks(self):
        """
        Test method for the HooksMain component.
        Verifies that the output contains expected strings in the correct order.
        """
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
        """
        Test method for the UserMain component.
        Verifies that password change and logout operations are successful.
        """
        output = StringIO()

        with redirect_stdout(output):
            self.user.main()

        result = output.getvalue()

        self.assertIn("Password changed successfully", result)
        self.assertIn("User logged out successfully", result)

    def test_Retry(self):
        """
        Test method for the RetryMain component.
        Verifies retry behavior under different failure scenarios.
        """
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
        """
        Test method for the ValidateMain component.
        Verifies validation results and callback behavior.
        """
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
        """
        Test method for the ValueMain component.
        Verifies value processing and exception handling.
        """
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

    def test_Queue(self):
        """
        Test method for the QueueMain component.
        Verifies queue behavior and task completion.
        """
        # Create a StringIO object to capture output
        output = StringIO()

        with redirect_stdout(output):
            self.queue.main()

        result = output.getvalue()

        """
        Submission time: 0.0000s
        Results: [1, 2, 3]
        """

        self.assertIn(f"Submission time: {0.0000}s", result)
        self.assertIn("Results: [1, 2, 3]", result)

    def test_Timeout(self):
        """
        Test method for the TimeoutMain component.
        Verifies timeout behavior, successful execution and exception handling.
        """
        output = StringIO()

        with redirect_stdout(output):
            self.timeout.main()

        result = output.getvalue()

        self.assertIn("All Timeout tests passed!", result)

    def test_Limiter(self):
        """
        Test method for the LimiterMain component.
        Verifies rate limiting behavior and exception handling.
        """
        output = StringIO()

        with redirect_stdout(output):
            self.limiter.main()

        result = output.getvalue()

        self.assertIn("All Limiter tests passed!", result)
    

if __name__ == "__main__":
    unittest.main()
