
import time
from pathlib import Path
from statistics import median

from src.chains.ecommerce import EcommerceChain
from src.utils.exporter import format_task1_markdown, save_single_report


def test_pipeline_overhead_under_threshold(
    tmp_path: Path, monkeypatch, mock_t1_llm
) -> None:
    monkeypatch.setattr("src.utils.exporter.REPORTS_DIR", tmp_path)

    execution_times = []

    for _ in range(3):
        start = time.perf_counter()

        result = EcommerceChain(llm=mock_t1_llm).run(
            "Measure e-commerce automation pipeline performance"
        )

        markdown = format_task1_markdown(result)

        save_single_report(
            "perf.md",
            markdown,
            result.model_dump(),
        )

        execution_times.append(time.perf_counter() - start)

    median_time = median(execution_times)

    assert median_time < 2.0
    assert (tmp_path / "perf.md").exists()
    assert all(elapsed >= 0 for elapsed in execution_times)
