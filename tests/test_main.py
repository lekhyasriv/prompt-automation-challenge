
import unittest
from unittest.mock import patch
from contextlib import redirect_stdout
from io import StringIO

import main


class TestMain(unittest.TestCase):

    @patch(
        "builtins.input",
        side_effect=["1", "Can AI automate e-commerce?"]
    )
    @patch(
        "main.analyze_ecommerce",
        return_value="Mock E-commerce output"
    )
    def test_ecommerce_selection(self, mock_task, mock_input):

        main.main()
        mock_task.assert_called_once()

    @patch("builtins.input", return_value="9")
    def test_invalid_selection(self, mock_input):

        output = StringIO()

        with redirect_stdout(output):
            main.main()

        self.assertIn("Invalid task selection", output.getvalue())

    @patch(
        "builtins.input",
        side_effect=["1", "Test question"]
    )
    @patch(
        "main.analyze_ecommerce",
        side_effect=Exception("Gemini API unavailable")
    )
    def test_api_error_handling(self, mock_task, mock_input):

        output = StringIO()

        with redirect_stdout(output):
            main.main()

        self.assertIn("Unexpected error occurred", output.getvalue())


if __name__ == "__main__":
    unittest.main()
