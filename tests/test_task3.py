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

    for section in [
        "### 1. Introduction: AI vs. Quantum Computing",
        "### 2. Automation Feasibility Across Criticality Tiers",
        "### 3. AI Technology Characteristics (5 Comparison Points)",
        "### 4. Quantum Computing Characteristics (5 Comparison Points)",
        "### 5. Major Risks",
        "### 6. Risk Mitigation Strategies",
        "### 7. Final Conclusion",
    ]:
        assert section in markdown

    assert "Quantum Hardware Errors" in markdown