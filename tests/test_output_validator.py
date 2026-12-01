
import unittest
import json

from utils.output_validator import validate_output


class TestOutputValidator(unittest.TestCase):

    def test_valid_ecommerce_output(self):

        output_data = {
            "feasibility_analysis": "AI automation is feasible with proper safeguards.",
            "examples": [
                {
                    "title": f"Example {i}",
                    "description": "AI can automate this operation.",
                    "automation_level": "Semi-Automated"
                }
                for i in range(1, 6)
            ],
            "risks": [
                {
                    "title": f"Risk {i}",
                    "description": "Potential operational risk.",
                    "likelihood": "Medium",
                    "impact": "High",
                    "affected_operation": "Order processing"
                }
                for i in range(1, 4)
            ],
            "mitigations": [
                {
                    "risk_title": f"Risk {i}",
                    "mitigation": "Apply monitoring and safeguards.",
                    "safeguards": "Use validation checks.",
                    "human_intervention": "Escalate unusual cases."
                }
                for i in range(1, 4)
            ],
            "final_conclusion": "AI automation is feasible with human oversight."
        }

        output = json.dumps(output_data)

        valid, errors = validate_output("ecommerce", output)

        self.assertTrue(valid)
        self.assertEqual(errors, [])

    def test_invalid_output(self):

        output = "AI can automate tasks."

        valid, errors = validate_output("ecommerce", output)

        self.assertFalse(valid)
        self.assertTrue(len(errors) > 0)

    def test_unknown_task(self):

        valid, errors = validate_output("unknown", "Some output")

        self.assertFalse(valid)


if __name__ == "__main__":
    unittest.main()
