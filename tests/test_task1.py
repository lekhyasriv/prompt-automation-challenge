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

    for section in [
        "### 1. Feasibility of AI Automation",
        "### 2. Five Practical E-commerce Automation Examples",
        "### 3. Major Risks and Challenges",
        "### 4. Risk Mitigation Strategies",
        "### 5. Final Conclusion",
    ]:
        assert section in markdown
