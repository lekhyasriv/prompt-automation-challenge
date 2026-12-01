
import unittest
import json
from unittest.mock import patch
from langchain_core.runnables import RunnableLambda

from tasks.task3_quantum import analyze_quantum
from schemas import Task3QuantumOutput
from utils.exceptions import InvalidQuestionError


class TestQuantum(unittest.TestCase):

    def test_empty_question(self):
        with self.assertRaises(InvalidQuestionError):
            analyze_quantum("")

    def test_valid_question(self):
        mock_response = Task3QuantumOutput(
            introduction="AI and quantum computing are distinct technologies.",
            low_criticality_points=[
                {
                    "heading": f"Low point {i}",
                    "explanation": "This is a low-criticality comparison."
                }
                for i in range(1, 6)
            ],
            medium_criticality_points=[
                {
                    "heading": f"Medium point {i}",
                    "explanation": "This is a medium-criticality comparison."
                }
                for i in range(1, 6)
            ],
            high_criticality_points=[
                {
                    "heading": f"High point {i}",
                    "explanation": "This is a high-criticality comparison."
                }
                for i in range(1, 6)
            ],
            risks_and_challenges=[
                {
                    "heading": f"Challenge {i}",
                    "explanation": "This is a potential technical challenge."
                }
                for i in range(1, 4)
            ],
            final_conclusion="AI and quantum computing can complement each other."
        )

        mock_structured_llm = RunnableLambda(
            lambda _: mock_response
        )

        with patch(
            "tasks.task3_quantum.get_structured_llm",
            return_value=mock_structured_llm
        ):
            result = analyze_quantum(
                "Compare AI and Quantum Computing."
            )

        parsed_result = json.loads(result)

        self.assertEqual(
            parsed_result["introduction"],
            "AI and quantum computing are distinct technologies."
        )
        self.assertEqual(len(parsed_result["low_criticality_points"]), 5)
        self.assertEqual(len(parsed_result["medium_criticality_points"]), 5)
        self.assertEqual(len(parsed_result["high_criticality_points"]), 5)
        self.assertEqual(len(parsed_result["risks_and_challenges"]), 3)


if __name__ == "__main__":
    unittest.main()
