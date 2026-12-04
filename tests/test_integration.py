
import json
import os
from pathlib import Path

import pytest
from langchain_core.runnables import RunnableLambda

from src.chains.ecommerce import EcommerceChain
from src.chains.medical import MedicalChain
from src.chains.quantum import QuantumChain
from src.exceptions import LLMExecutionError
from src.llm import get_gemini_llm
from src.utils.exporter import (
    format_task1_markdown,
    format_task2_markdown,
    format_task3_markdown,
    save_single_report,
)


def test_integration_lcel_pipeline_and_report_persistence(
    tmp_path: Path,
    monkeypatch,
    mock_t1_llm,
    mock_t2_llm,
    mock_t3_llm,
) -> None:
    monkeypatch.setattr("src.utils.exporter.REPORTS_DIR", tmp_path)

    # Execute all three task pipelines.
    t1 = EcommerceChain(llm=mock_t1_llm).run(
        "E-commerce integration test"
    )
    t2 = MedicalChain(llm=mock_t2_llm).run(
        "Medical integration test"
    )
    t3 = QuantumChain(llm=mock_t3_llm).run(
        "Quantum integration test"
    )

    reports = [
        ("task1_ecommerce.md", format_task1_markdown(t1), t1),
        ("task2_medical.md", format_task2_markdown(t2), t2),
        ("task3_quantum.md", format_task3_markdown(t3), t3),
    ]

    # Save and verify all Markdown and JSON reports.
    for filename, markdown, result in reports:
        save_single_report(
            filename,
            markdown,
            result.model_dump(),
        )

        markdown_path = tmp_path / filename
        json_path = markdown_path.with_suffix(".json")

        assert markdown_path.exists()
        assert json_path.exists()

        assert markdown_path.read_text(encoding="utf-8") == markdown

        saved_data = json.loads(json_path.read_text(encoding="utf-8"))
        assert saved_data == result.model_dump()

    # Verify that every task generated a conclusion.
    assert t1.final_conclusion
    assert t2.final_conclusion
    assert t3.final_conclusion


def test_exception_handling_wraps_api_and_network_failures() -> None:
    def broken_api_call(_):
        raise ConnectionError("Simulated Gemini API network timeout")

    failing_llm = RunnableLambda(broken_api_call)
    chain = EcommerceChain(llm=failing_llm)

    with pytest.raises(
        LLMExecutionError,
        match="Simulated Gemini API network timeout",
    ):
        chain.run("Valid e-commerce query that triggers network failure")


def test_invalid_llm_response_is_wrapped_in_execution_error() -> None:
    invalid_llm = RunnableLambda(
        lambda _: {"unexpected_field": "invalid response"}
    )
    chain = EcommerceChain(llm=invalid_llm)

    with pytest.raises(LLMExecutionError):
        chain.run("Valid e-commerce query with invalid model response")


@pytest.mark.skipif(
    os.getenv("RUN_LIVE_GEMINI_TESTS") != "1"
    or not os.getenv("GOOGLE_API_KEY"),
    reason="Set RUN_LIVE_GEMINI_TESTS=1 to enable the live Gemini API test.",
)
def test_live_langchain_gemini_connection() -> None:
    llm = get_gemini_llm()
    response = llm.invoke("Reply with the single word: OK")
    assert "OK" in response.text.upper()
