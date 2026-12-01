
import json
from pathlib import Path

from src.schemas import (
    Task1EcommerceOutput,
    Task2MedicalOutput,
    Task3QuantumOutput,
)


REPORTS_DIR = Path("reports")


def format_task1_markdown(t1: Task1EcommerceOutput) -> str:
    examples_md = "\n".join(
        f"{i}. **{item.title}**\n"
        f"   - Description: {item.description}\n"
        f"   - Automation level: {item.automation_level}"
        for i, item in enumerate(t1.examples, start=1)
    )

    risks_md = "\n".join(
        f"{i}. **{risk.title}**\n"
        f"   - Description: {risk.description}\n"
        f"   - Likelihood: {risk.likelihood}\n"
        f"   - Impact: {risk.impact}\n"
        f"   - Affected operation: {risk.affected_operation}"
        for i, risk in enumerate(t1.risks, start=1)
    )

    mitigations_md = "\n".join(
        f"{i}. **{item.risk_title}**\n"
        f"   - Prevention: {item.reduction_prevention}\n"
        f"   - Technical safeguards: {item.technical_safeguards}\n"
        f"   - Human intervention: {item.human_intervention}"
        for i, item in enumerate(t1.mitigations, start=1)
    )

    return (
        "### 1. Feasibility of AI Automation\n\n"
        f"{t1.feasibility_analysis}\n\n---\n\n"
        "### 2. Five Practical E-commerce Automation Examples\n\n"
        f"{examples_md}\n\n---\n\n"
        "### 3. Major Risks and Challenges\n\n"
        f"{risks_md}\n\n---\n\n"
        "### 4. Risk Mitigation Strategies\n\n"
        f"{mitigations_md}\n\n---\n\n"
        "### 5. Final Conclusion\n\n"
        f"{t1.final_conclusion}\n"
    )


def format_task2_markdown(t2: Task2MedicalOutput) -> str:
    pros_md = "\n".join(
        f"{i}. **{item.heading}:** {item.explanation}"
        for i, item in enumerate(t2.pros, start=1)
    )

    cons_md = "\n".join(
        f"{i}. **{item.heading}:** {item.explanation}"
        for i, item in enumerate(t2.cons, start=1)
    )

    risks_md = "\n".join(
        f"{i}. **{risk.title}**\n"
        f"   - Description: {risk.description}\n"
        f"   - Likelihood: {risk.likelihood}\n"
        f"   - Impact: {risk.impact}\n"
        f"   - Affected operation: {risk.affected_operation}"
        for i, risk in enumerate(t2.risks, start=1)
    )

    mitigations_md = "\n".join(
        f"{i}. **{item.risk_title}**\n"
        f"   - Prevention: {item.reduction_prevention}\n"
        f"   - Technical safeguards: {item.technical_safeguards}\n"
        f"   - Human intervention: {item.human_intervention}"
        for i, item in enumerate(t2.mitigations, start=1)
    )

    return (
        "### 1. Feasibility & Safety Assessment\n\n"
        f"{t2.is_possible_and_safe}\n\n---\n\n"
        "### 2. Pros of Medical AI Automation (5 Points)\n\n"
        f"{pros_md}\n\n---\n\n"
        "### 3. Cons of Medical AI Automation (5 Points)\n\n"
        f"{cons_md}\n\n---\n\n"
        "### 4. Major Risks and Challenges\n\n"
        f"{risks_md}\n\n---\n\n"
        "### 5. Risk Mitigation Strategies\n\n"
        f"{mitigations_md}\n\n---\n\n"
        "### 6. Final Conclusion\n\n"
        f"{t2.final_conclusion}\n"
    )


def format_task3_markdown(t3: Task3QuantumOutput) -> str:
    ai_md = "\n".join(
        f"{i}. **{item.heading}:** {item.explanation}"
        for i, item in enumerate(t3.ai_comparison_points, start=1)
    )

    q_md = "\n".join(
        f"{i}. **{item.heading}:** {item.explanation}"
        for i, item in enumerate(t3.quantum_comparison_points, start=1)
    )

    risks_md = "\n".join(
        f"{i}. **{risk.title}**\n"
        f"   - Description: {risk.description}\n"
        f"   - Likelihood: {risk.likelihood}\n"
        f"   - Impact: {risk.impact}\n"
        f"   - Affected operation: {risk.affected_operation}"
        for i, risk in enumerate(t3.risks, start=1)
    )

    mitigations_md = "\n".join(
        f"{i}. **{item.risk_title}**\n"
        f"   - Prevention: {item.reduction_prevention}\n"
        f"   - Technical safeguards: {item.technical_safeguards}\n"
        f"   - Human intervention: {item.human_intervention}"
        for i, item in enumerate(t3.mitigations, start=1)
    )

    return (
        "### 1. Introduction: AI vs. Quantum Computing\n\n"
        f"{t3.introduction}\n\n---\n\n"
        "### 2. Automation Feasibility Across Criticality Tiers\n\n"
        f"- **Low-Criticality Tasks:** {t3.low_criticality_feasibility}\n\n"
        f"- **Medium-Criticality Tasks:** {t3.medium_criticality_feasibility}\n\n"
        f"- **High-Criticality Tasks:** {t3.high_criticality_feasibility}\n\n---\n\n"
        "### 3. AI Technology Characteristics (5 Comparison Points)\n\n"
        f"{ai_md}\n\n---\n\n"
        "### 4. Quantum Computing Characteristics (5 Comparison Points)\n\n"
        f"{q_md}\n\n---\n\n"
        "### 5. Major Risks\n\n"
        f"{risks_md}\n\n---\n\n"
        "### 6. Risk Mitigation Strategies\n\n"
        f"{mitigations_md}\n\n---\n\n"
        "### 7. Final Conclusion\n\n"
        f"{t3.final_conclusion}\n"
    )


def save_single_report(
    filename: str,
    markdown: str,
    data: dict,
) -> None:
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    markdown_path = REPORTS_DIR / filename
    json_path = markdown_path.with_suffix(".json")

    markdown_path.write_text(markdown, encoding="utf-8")
    json_path.write_text(
        json.dumps(data, indent=4, ensure_ascii=False),
        encoding="utf-8",
    )
