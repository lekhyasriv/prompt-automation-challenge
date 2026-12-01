
import unittest
import json
from unittest.mock import patch
from langchain_core.runnables import RunnableLambda

from tasks.task2_medical import analyze_medical
from schemas import Task2MedicalOutput
from utils.exceptions import InvalidQuestionError


class TestMedical(unittest.TestCase):

    def test_empty_question(self):
        with self.assertRaises(InvalidQuestionError):
            analyze_medical("")

    def test_valid_question(self):
        mock_response = Task2MedicalOutput(
            feasibility_analysis="AI can assist medical professionals.",
            advantages=[
                {
                    "heading": f"Advantage {i}",
                    "explanation": "AI can improve efficiency in healthcare."
                }
                for i in range(1, 6)
            ],
            disadvantages=[
                {
                    "heading": f"Disadvantage {i}",
                    "explanation": "AI has limitations in healthcare."
                }
                for i in range(1, 6)
            ],
            risks=[
                {
                    "title": f"Risk {i}",
                    "description": "Potential healthcare risk.",
                    "likelihood": "Medium",
                    "impact": "High",
                    "affected_operation": "Medical diagnosis"
                }
                for i in range(1, 4)
            ],
            mitigations=[
                {
                    "risk_title": f"Risk {i}",
                    "mitigation": "Apply appropriate safeguards.",
                    "safeguards": "Use validation and monitoring.",
                    "human_intervention": "Involve qualified medical professionals."
                }
                for i in range(1, 4)
            ],
            final_conclusion="AI should support, not replace, medical professionals."
        )

        mock_structured_llm = RunnableLambda(
            lambda _: mock_response
        )

        with patch(
            "tasks.task2_medical.get_structured_llm",
            return_value=mock_structured_llm
        ):
            result = analyze_medical(
                "Can AI automate medical diagnosis?"
            )

        parsed_result = json.loads(result)

        self.assertEqual(
            parsed_result["feasibility_analysis"],
            "AI can assist medical professionals."
        )
        self.assertEqual(len(parsed_result["advantages"]), 5)
        self.assertEqual(len(parsed_result["disadvantages"]), 5)
        self.assertEqual(len(parsed_result["risks"]), 3)
        self.assertEqual(len(parsed_result["mitigations"]), 3)


if __name__ == "__main__":
    unittest.main()
