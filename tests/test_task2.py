
from src.chains.medical import MedicalChain
from src.utils.exporter import format_task2_markdown


def test_task2_functional_and_output_sections(mock_t2_llm) -> None:
    result = MedicalChain(llm=mock_t2_llm).run(
        "Is it safe to automate medical domain tasks?"
    )

    assert len(result.pros) == 5
    assert len(result.cons) == 5
    assert len(result.risks) == 3
    assert len(result.mitigations) == 3

    markdown = format_task2_markdown(result)

    sections = [
        "### 1. Feasibility & Safety Assessment",
        "### 2. Pros of Medical AI Automation (5 Points)",
        "### 3. Cons of Medical AI Automation (5 Points)",
        "### 4. Major Risks and Challenges",
        "### 5. Risk Mitigation Strategies",
        "### 6. Final Conclusion",
    ]

    for section in sections:
        assert section in markdown

    # Verify section ordering.
    positions = [markdown.index(section) for section in sections]
    assert positions == sorted(positions)

    # Verify feasibility assessment and conclusion.
    assert result.is_possible_and_safe in markdown
    assert result.final_conclusion in markdown

    # Verify all pros.
    for index, item in enumerate(result.pros, start=1):
        assert f"{index}. **{item.heading}:**" in markdown
        assert item.explanation in markdown

    # Verify all cons.
    for index, item in enumerate(result.cons, start=1):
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
