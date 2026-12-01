
from tasks.task3_quantum import analyze_quantum
from tasks.task2_medical import analyze_medical
from tasks.task1_ecommerce import analyze_ecommerce
from utils.report_exporter import export_report
from utils.output_validator import validate_output
import sys
from pathlib import Path

# Get the project root directory
ROOT = Path(__file__).resolve().parents[1]

# Add project root before importing project modules
sys.path.insert(0, str(ROOT))


TASKS = {
    "ecommerce": {
        "function": analyze_ecommerce,
        "question": "Can AI safely automate product recommendations, inventory management and order processing in e-commerce?"
    },
    "medical": {
        "function": analyze_medical,
        "question": "Can AI safely automate medical diagnosis and treatment decisions in hospitals?"
    },
    "quantum": {
        "function": analyze_quantum,
        "question": "Compare traditional AI and Quantum Computing for automation across different criticality levels."
    }
}


def run_integration_tests():

    passed = 0
    failed = 0

    print("\n=== GEMINI INTEGRATION TESTING ===")

    for task_name, details in TASKS.items():

        print(f"\nTesting: {task_name.upper()}")

        try:
            result = details["function"](details["question"])

            if not isinstance(result, str) or not result.strip():
                raise ValueError("Empty or invalid AI response")

            valid, errors = validate_output(task_name, result)

            if not valid:
                print("Output validation: FAILED")
                print("Errors:", errors)
                failed += 1
                continue

            json_path, markdown_path = export_report(
                task_name,
                details["question"],
                result
            )

            print("API connection: SUCCESS")
            print("Response received: SUCCESS")
            print("Output validation: PASSED")
            print(f"JSON report saved: {json_path.name}")
            print(f"Markdown report saved: {markdown_path.name}")
            print("INTEGRATION TEST: PASSED")

            passed += 1

        except Exception as error:
            print("INTEGRATION TEST: FAILED")
            print("Error:", error)
            failed += 1

    print("\n=== INTEGRATION TEST SUMMARY ===")
    print("Passed:", passed)
    print("Failed:", failed)
    print("Total:", passed + failed)

    if failed:
        sys.exit(1)

    print("\nAll integration tests passed!")


if __name__ == "__main__":
    run_integration_tests()
