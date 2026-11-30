
from tasks.task1_ecommerce import analyze_ecommerce
from tasks.task2_medical import analyze_medical
from tasks.task3_quantum import analyze_quantum


def main():
    print("\n=== PROMPT AUTOMATION CHALLENGE ===")
    print("1. E-commerce Automation")
    print("2. Medical Automation")
    print("3. AI vs Quantum Computing")

    choice = input("\nSelect a task: ").strip()

    tasks = {
        "1": analyze_ecommerce,
        "2": analyze_medical,
        "3": analyze_quantum
    }

    if choice not in tasks:
        print("Invalid task selection.")
        return

    question = input("\nEnter your question: ")

    try:
        print("\nAnalyzing your question...\n")

        result = tasks[choice](question)

        print("=== AI ANALYSIS ===\n")
        print(result)

    except ValueError as e:
        print(f"Input Error: {e}")

    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    main()
