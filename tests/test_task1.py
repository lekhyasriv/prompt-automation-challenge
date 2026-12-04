
from src.chains.ecommerce import EcommerceChain
from src.utils.exporter import format_task1_markdown


def test_task1_functional_and_output_sections(mock_t1_llm) -> None:
    result = EcommerceChain(llm=mock_t1_llm).run(
        "Can AI automate e-commerce recommendations?"
    )

    assert len(result.examples) == 5
    assert len(result.risks) == 3
    assert len(result.mitigations) == 3

    markdown = format_task1_markdown(result)

    sections = [
        "### 1. Feasibility of AI Automation",
        "### 2. Five Practical E-commerce Automation Examples",
        "### 3. Major Risks and Challenges",
        "### 4. Risk Mitigation Strategies",
        "### 5. Final Conclusion",
    ]

    for section in sections:
        assert section in markdown

    # Verify that sections appear in the correct order.
    positions = [markdown.index(section) for section in sections]
    assert positions == sorted(positions)

    # Verify feasibility analysis and conclusion.
    assert result.feasibility_analysis in markdown
    assert result.final_conclusion in markdown

    # Verify every example is exported.
    for index, item in enumerate(result.examples, start=1):
        assert f"{index}. **{item.title}**" in markdown
        assert item.description in markdown
        assert item.automation_level in markdown

    # Verify every risk is exported.
    for index, risk in enumerate(result.risks, start=1):
        assert f"{index}. **{risk.title}**" in markdown
        assert risk.description in markdown
        assert risk.likelihood in markdown
        assert risk.impact in markdown
        assert risk.affected_operation in markdown

    # Verify every mitigation is exported.
    for index, item in enumerate(result.mitigations, start=1):
        assert f"{index}. **{item.risk_title}**" in markdown
        assert item.reduction_prevention in markdown
        assert item.technical_safeguards in markdown
        assert item.human_intervention in markdown

    assert markdown.endswith("\n")
