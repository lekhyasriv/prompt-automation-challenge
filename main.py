import json
from pathlib import Path

from src.chains.ecommerce import EcommerceChain
from src.chains.medical import MedicalChain
from src.chains.quantum import QuantumChain
from src.exceptions import PromptAutomationError
from src.evaluation.quality_evaluator import QualityEvaluator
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


def save_quality_report(filename: str, report: dict) -> Path:
    reports_dir = Path("reports")
    reports_dir.mkdir(parents=True, exist_ok=True)

    report_path = reports_dir / filename
    report_path.write_text(
        json.dumps(report, indent=4, ensure_ascii=False),
        encoding="utf-8",
    )

    return report_path


def display_quality_summary(evaluation) -> None:
    print("\n=== QUALITY EVALUATION ===")
    print(f"Overall Score: {evaluation.overall_score:.2f}/100")

    for dimension in evaluation.dimensions:
        print(
            f"{dimension.name.title():<15} "
            f"{dimension.score:>6.2f}/100 "
            f"(Weight: {dimension.weight}%)"
        )

    print(f"\nFindings: {len(evaluation.warnings)}")
    print(f"Recommendations: {len(evaluation.recommendations)}")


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
            result = EcommerceChain().run(user_question)
            markdown_out = format_task1_markdown(result)
            report_name = "task1_ecommerce.md"

        elif choice == "2":
            result = MedicalChain().run(user_question)
            markdown_out = format_task2_markdown(result)
            report_name = "task2_medical.md"

        else:
            result = QuantumChain().run(user_question)
            markdown_out = format_task3_markdown(result)
            report_name = "task3_quantum.md"

        # Preserve the original report generation.
        save_single_report(
            report_name,
            markdown_out,
            result.model_dump(),
        )

        txt_file = save_plain_text_output(choice, markdown_out)
        print(f"Saved plain-text report to: {txt_file}\n")

        # Quality evaluation runs independently of report generation.
        try:
            evaluation = QualityEvaluator().evaluate(result)

            quality_file = save_quality_report(
                f"task{choice}_quality.json",
                evaluation.to_dict(),
            )

            print(f"Saved quality report to: {quality_file}")
            display_quality_summary(evaluation)

        except Exception:
            print("\nQuality evaluation could not be completed.")
            print("The original AI report was saved successfully.")

        print("\n=== AI ANALYSIS ===\n")
        print(markdown_out)

    except PromptAutomationError:
        print("\nPipeline Error: The request could not be completed.")
        print("Check your input and API configuration, then try again.")

    except Exception:
        print("\nUnexpected application error.")
        print("Please check the application configuration and try again.")


if __name__ == "__main__":
    main()
