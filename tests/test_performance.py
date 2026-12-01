import time
from pathlib import Path

from src.chains.ecommerce import EcommerceChain
from src.utils.exporter import format_task1_markdown, save_single_report


def test_pipeline_overhead_under_threshold(
    tmp_path: Path, monkeypatch, mock_t1_llm
) -> None:
    monkeypatch.setattr("src.utils.exporter.REPORTS_DIR", tmp_path)

    start = time.perf_counter()
    res = EcommerceChain(llm=mock_t1_llm).run(
    "Measure e-commerce automation pipeline performance"
)
    save_single_report("perf.md", format_task1_markdown(res), res.model_dump())
    elapsed = time.perf_counter() - start

    assert elapsed < 0.5
