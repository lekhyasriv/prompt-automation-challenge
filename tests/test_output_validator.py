
import unittest

from utils.output_validator import validate_output


class TestOutputValidator(unittest.TestCase):

    def test_valid_ecommerce_output(self):

        output = """
        Feasibility
        Examples
        Risk Mitigation
        Conclusion
        """ + ("AI automation analysis. " * 15)

        valid, missing = validate_output("ecommerce", output)

        self.assertTrue(valid)
        self.assertEqual(missing, [])

    def test_invalid_output(self):

        output = "AI can automate tasks."

        valid, missing = validate_output("ecommerce", output)

        self.assertFalse(valid)
        self.assertTrue(len(missing) > 0)

    def test_unknown_task(self):

        valid, missing = validate_output("unknown", "Some output")

        self.assertFalse(valid)


if __name__ == "__main__":
    unittest.main()
