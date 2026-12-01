
import unittest
import json
import tempfile
from pathlib import Path
from unittest.mock import patch

from utils.report_exporter import export_report, convert_to_markdown


class TestReportExporter(unittest.TestCase):

    def test_exports_json_and_markdown(self):
        output_data = {
            "feasibility_analysis": "AI automation is feasible.",
            "examples": [
                {
                    "title": "Product recommendations",
                    "description": "AI suggests relevant products."
                }
            ],
            "final_conclusion": "AI can improve efficiency."
        }

        output = json.dumps(output_data)

        with tempfile.TemporaryDirectory() as temp_dir:
            with patch("utils.report_exporter.OUTPUT_DIR", Path(temp_dir)):
                json_path, markdown_path = export_report(
                    "ecommerce",
                    "Can AI automate product recommendations?",
                    output
                )

                self.assertTrue(json_path.exists())
                self.assertTrue(markdown_path.exists())

                with open(json_path, encoding="utf-8") as file:
                    report = json.load(file)

                self.assertEqual(report["task"], "ecommerce")
                self.assertEqual(
                    report["question"],
                    "Can AI automate product recommendations?"
                )
                self.assertIn("generated_at", report)
                self.assertEqual(
                    report["analysis"]["final_conclusion"],
                    "AI can improve efficiency."
                )

                markdown = markdown_path.read_text(encoding="utf-8")
                self.assertIn("# Ecommerce Automation Report", markdown)
                self.assertIn("AI can improve efficiency.", markdown)

    def test_rejects_invalid_json(self):
        with self.assertRaises(ValueError):
            export_report("ecommerce", "Valid question here", "Not JSON")

    def test_rejects_unknown_task(self):
        with self.assertRaises(ValueError):
            export_report("unknown", "Valid question here", "{}")

    def test_converts_data_to_markdown(self):
        data = {
            "final_conclusion": "AI improves efficiency."
        }

        markdown = convert_to_markdown(data)

        self.assertIn("## Final Conclusion", markdown)
        self.assertIn("AI improves efficiency.", markdown)


if __name__ == "__main__":
    unittest.main()
