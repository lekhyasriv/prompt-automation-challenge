
import unittest
from unittest.mock import patch
from langchain_core.runnables import RunnableLambda
from langchain_core.messages import AIMessage

from tasks.task1_ecommerce import analyze_ecommerce


class TestEcommerce(unittest.TestCase):

    def test_empty_question(self):
        with self.assertRaises(ValueError):
            analyze_ecommerce("")

    def test_valid_question(self):
        mock_llm = RunnableLambda(
            lambda prompt: AIMessage(content="Mock AI response")
        )

        with patch("tasks.task1_ecommerce.llm", mock_llm):
            result = analyze_ecommerce(
                "Can AI automate product recommendations?"
            )

        self.assertIn("Mock AI response", result)


if __name__ == "__main__":
    unittest.main()
