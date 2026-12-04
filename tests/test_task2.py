from src.chains.medical import MedicalChain
from src.utils.exporter import format_task2_markdown


def test_task2_functional_and_output_sections(mock_t2_llm) -> None:
    result = MedicalChain(llm=mock_t2_llm).run(
        "Is it safe to automate medical domain tasks?"
    )

    assert len(result.pros) == 5
    assert len(result.cons) == 5

    markdown = format_task2_markdown(result)

    for section in [
        "### 1. Feasibility & Safety Assessment",
        "### 2. Pros of Medical AI Automation (5 Points)",
        "### 3. Cons of Medical AI Automation (5 Points)",
        "### 4. Major Risks and Challenges",
        "### 5. Risk Mitigation Strategies",
        "### 6. Final Conclusion",
    ]:
        assert section in markdown
