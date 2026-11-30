
import sys
from pathlib import Path

# Get the project root directory
ROOT = Path(__file__).resolve().parents[1]

# Add project root before importing any project modules
sys.path.insert(0, str(ROOT))

from utils.output_validator import validate_output
from tasks.task3_quantum import analyze_quantum
from tasks.task2_medical import analyze_medical
from tasks.task1_ecommerce import analyze_ecommerce


OUTPUT_DIR = ROOT / "outputs"

TASKS = {
    "ecommerce": {
        "function": analyze_ecommerce,
        "question": "Can AI safely automate product recommendations, inventory management and order processing in e-commerce?",
        "file": "task1_ecommerce.txt"
    },
    "medical": {
        "function": analyze_medical,
        "question": "Can AI safely automate medical diagnosis and treatment decisions in hospitals?",
        "file": "task2_medical.txt"
    },
    "quantum": {
        "function": analyze_quantum,
        "question": "Compare traditional AI and Quantum Computing for automation across different criticality levels.",
        "file": "task3_quantum.txt"
    }
}


def run_integration_tests():

    OUTPUT_DIR.mkdir(exist_ok=True)

    passed = 0
    failed = 0

    print("\n=== GEMINI INTEGRATION TESTING ===")

    for task_name, details in TASKS.items():

        print(f"\nTesting: {task_name.upper()}")

        try:
            result = details["function"](details["question"])

            if not isinstance(result, str) or not result.strip():
                raise ValueError("Empty or invalid AI response")

            output_file = OUTPUT_DIR / details["file"]

            with open(output_file, "w", encoding="utf-8") as file:
                file.write("TASK: " + task_name.upper() + "\n")
                file.write("QUESTION: " + details["question"] + "\n\n")
                file.write(result)

            print("API connection: SUCCESS")
            print("Response received: SUCCESS")
            print(f"Output saved: {output_file.name}")

            valid, missing = validate_output(task_name, result)

            if valid:
                print("Output validation: PASSED")
                print("INTEGRATION TEST: PASSED")
                passed += 1
            else:
                print("Output validation: FAILED")
                print("Missing sections:", missing)
                failed += 1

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
