from src.chains.ecommerce import EcommerceChain
from src.chains.medical import MedicalChain
from src.chains.quantum import QuantumChain
from src.exceptions import PromptAutomationError
from src.utils.exporter import (
    format_task1_markdown,
    format_task2_markdown,
    format_task3_markdown,
    save_single_report,
)
from src.utils.txt_exporter import save_plain_text_output


DEFAULT_QUESTIONS = {
    "1": "Can AI safely automate product recommendations, inventory management and order processing in e-commerce?",
    "2": "Is it possible and safe to automate high criticality tasks like medical domain? Provide 5 bullet points each with Pros and cons. Is there any risk and is it possible to mitigate the risk?",
    "3": "Is it possible to automate low, medium, high criticality tasks using Quantum computing technology? Provide 5 bullet points each comparing AI technology with Quantum computing.",
}


def main() -> None:
    print("\n=== PROMPT AUTOMATION CHALLENGE ===")
    print("1. E-commerce Automation (Medium Criticality)")
    print("2. Medical Domain Automation (High Criticality)")
    print("3. Quantum Computing vs AI (Low / Medium / High Criticality)\n")

    choice = input("Select a task (1, 2, or 3): ").strip()

    if choice not in DEFAULT_QUESTIONS:
        print("Invalid selection. Please choose 1, 2, or 3.")
        return

    user_question = input(
        "\nEnter your question (or press Enter for default): "
    ).strip()

    if not user_question:
        user_question = DEFAULT_QUESTIONS[choice]

    print("\nAnalyzing your question...\n")

    try:
        if choice == "1":
            result1 = EcommerceChain().run(user_question)
            markdown_out = format_task1_markdown(result1)
            save_single_report(
                "task1_ecommerce.md",
                markdown_out,
                result1.model_dump(),
            )

        elif choice == "2":
            result2 = MedicalChain().run(user_question)
            markdown_out = format_task2_markdown(result2)
            save_single_report(
                "task2_medical.md",
                markdown_out,
                result2.model_dump(),
            )

        else:
            result3 = QuantumChain().run(user_question)
            markdown_out = format_task3_markdown(result3)
            save_single_report(
                "task3_quantum.md",
                markdown_out,
                result3.model_dump(),
            )

        txt_file = save_plain_text_output(choice, markdown_out)
        print(f"Saved plain-text report to: {txt_file}\n")

        print("=== AI ANALYSIS ===\n")
        print(markdown_out)

    except PromptAutomationError as err:
        print(f"Pipeline Error: {err}")

    except Exception as err:
        print(f"Unexpected Error: {err}")


if __name__ == "__main__":
    main()
