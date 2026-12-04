
from src.chains.quantum import QuantumChain
from src.utils.exporter import format_task3_markdown


def test_task3_functional_and_output_sections(mock_t3_llm) -> None:
    result = QuantumChain(llm=mock_t3_llm).run(
        "Compare AI and Quantum computing across criticality levels."
    )

    assert len(result.ai_comparison_points) == 5
    assert len(result.quantum_comparison_points) == 5
    assert len(result.risks) == 3
    assert len(result.mitigations) == 3

    markdown = format_task3_markdown(result)

    sections = [
        "### 1. Introduction: AI vs. Quantum Computing",
        "### 2. Automation Feasibility Across Criticality Tiers",
        "### 3. AI Technology Characteristics (5 Comparison Points)",
        "### 4. Quantum Computing Characteristics (5 Comparison Points)",
        "### 5. Major Risks",
        "### 6. Risk Mitigation Strategies",
        "### 7. Final Conclusion",
    ]

    for section in sections:
        assert section in markdown

    # Verify section ordering.
    positions = [markdown.index(section) for section in sections]
    assert positions == sorted(positions)

    # Verify introduction, feasibility levels and conclusion.
    assert result.introduction in markdown
    assert result.low_criticality_feasibility in markdown
    assert result.medium_criticality_feasibility in markdown
    assert result.high_criticality_feasibility in markdown
    assert result.final_conclusion in markdown

    # Verify all AI comparison points.
    for index, item in enumerate(result.ai_comparison_points, start=1):
        assert f"{index}. **{item.heading}:**" in markdown
        assert item.explanation in markdown

    # Verify all Quantum comparison points.
    for index, item in enumerate(result.quantum_comparison_points, start=1):
        assert f"{index}. **{item.heading}:**" in markdown
        assert item.explanation in markdown

    # Verify all risks.
    for index, risk in enumerate(result.risks, start=1):
        assert f"{index}. **{risk.title}**" in markdown
        assert risk.description in markdown
        assert risk.likelihood in markdown
        assert risk.impact in markdown
        assert risk.affected_operation in markdown

    # Verify all mitigations.
    for index, item in enumerate(result.mitigations, start=1):
        assert f"{index}. **{item.risk_title}**" in markdown
        assert item.reduction_prevention in markdown
        assert item.technical_safeguards in markdown
        assert item.human_intervention in markdown

    assert markdown.endswith("\n")
