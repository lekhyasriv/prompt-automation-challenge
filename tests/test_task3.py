
import unittest
from unittest.mock import patch
from langchain_core.runnables import RunnableLambda
from langchain_core.messages import AIMessage

from tasks.task3_quantum import analyze_quantum


class TestQuantum(unittest.TestCase):

    def test_empty_question(self):
        with self.assertRaises(ValueError):
            analyze_quantum("")

    def test_valid_question(self):
        mock_llm = RunnableLambda(
            lambda prompt: AIMessage(content="Mock AI response")
        )

        with patch("tasks.task3_quantum.llm", mock_llm):
            result = analyze_quantum(
                "Compare AI and Quantum Computing."
            )

        self.assertIn("Mock AI response", result)


if __name__ == "__main__":
    unittest.main()
