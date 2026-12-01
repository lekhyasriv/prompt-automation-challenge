
import unittest
import json
from unittest.mock import patch
from langchain_core.runnables import RunnableLambda

from tasks.task1_ecommerce import analyze_ecommerce
from schemas import Task1EcommerceOutput
from utils.exceptions import InvalidQuestionError


class TestEcommerce(unittest.TestCase):

    def test_empty_question(self):
        with self.assertRaises(InvalidQuestionError):
            analyze_ecommerce("")

    def test_valid_question(self):

        mock_response = Task1EcommerceOutput(
            feasibility_analysis="AI automation is feasible.",
            examples=[
                {
                    "title": f"Example {i}",
                    "description": "AI automates this operation.",
                    "automation_level": "Semi-Automated"
                }
                for i in range(1, 6)
            ],
            risks=[
                {
                    "title": f"Risk {i}",
                    "description": "Potential operational risk.",
                    "likelihood": "Medium",
                    "impact": "Medium",
                    "affected_operation": "Order processing"
                }
                for i in range(1, 4)
            ],
            mitigations=[
                {
                    "risk_title": f"Risk {i}",
                    "mitigation": "Apply monitoring.",
                    "safeguards": "Use validation checks.",
                    "human_intervention": "Escalate unusual cases."
                }
                for i in range(1, 4)
            ],
            final_conclusion="AI automation is feasible with safeguards."
        )

        mock_structured_llm = RunnableLambda(
            lambda _: mock_response
        )

        with patch(
            "tasks.task1_ecommerce.get_structured_llm",
            return_value=mock_structured_llm
        ):
            result = analyze_ecommerce(
                "Can AI automate product recommendations?"
            )

        parsed_result = json.loads(result)

        self.assertEqual(
            parsed_result["feasibility_analysis"],
            "AI automation is feasible."
        )
        self.assertEqual(len(parsed_result["examples"]), 5)
        self.assertEqual(len(parsed_result["risks"]), 3)
        self.assertEqual(len(parsed_result["mitigations"]), 3)


if __name__ == "__main__":
    unittest.main()
