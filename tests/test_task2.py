
import unittest
from unittest.mock import patch
from langchain_core.runnables import RunnableLambda
from langchain_core.messages import AIMessage

from tasks.task2_medical import analyze_medical


class TestMedical(unittest.TestCase):

    def test_empty_question(self):
        with self.assertRaises(ValueError):
            analyze_medical("")

    def test_valid_question(self):
        mock_llm = RunnableLambda(
            lambda prompt: AIMessage(content="Mock AI response")
        )

        with patch("tasks.task2_medical.llm", mock_llm):
            result = analyze_medical(
                "Can AI automate medical diagnosis?"
            )

        self.assertIn("Mock AI response", result)


if __name__ == "__main__":
    unittest.main()
