
from tasks.task1_ecommerce import analyze_ecommerce
from tasks.task2_medical import analyze_medical
from tasks.task3_quantum import analyze_quantum

from utils.output_validator import validate_output
from utils.report_exporter import export_report
from utils.exceptions import PromptAutomationError, InvalidQuestionError


def main():

    print("\n=== PROMPT AUTOMATION CHALLENGE ===")
    print("1. E-commerce Automation")
    print("2. Medical Automation")
    print("3. AI vs Quantum Computing")

    tasks = {
        "1": (analyze_ecommerce, "ecommerce"),
        "2": (analyze_medical, "medical"),
        "3": (analyze_quantum, "quantum")
    }

    choice = input("\nSelect a task: ").strip()

    if choice not in tasks:
        print("Invalid task selection.")
        return

    question = input("\nEnter your question: ")

    try:
        print("\nAnalyzing your question...\n")

        task_function, task_name = tasks[choice]

        result = task_function(question)

        print("=== OUTPUT VALIDATION ===")

        is_valid, errors = validate_output(
            task_name,
            result
        )

        if not is_valid:
            print("Output validation failed.")

            for error in errors:
                print(f"- {error}")

            return

        print("Output validation successful!")

        json_path, markdown_path = export_report(
            task_name,
            question,
            result
        )

        print("\n=== AI ANALYSIS ===\n")
        print(result)

        print("\n=== REPORTS SAVED ===")
        print(f"JSON: {json_path}")
        print(f"Markdown: {markdown_path}")

    except InvalidQuestionError as error:
        print(f"Input Error: {error}")

    except PromptAutomationError as error:
        print(f"Application Error: {error}")

    except ValueError as error:
        print(f"Input Error: {error}")

    except Exception as error:
        print(f"Unexpected error occurred: {error}")


if __name__ == "__main__":
    main()
