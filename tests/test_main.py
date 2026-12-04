
import json
from unittest.mock import MagicMock

import main as app

from src.evaluation.quality_evaluator import QualityEvaluator
from src.schemas import Task1EcommerceOutput
from main import save_quality_report, display_quality_summary


def test_quality_report_is_saved_as_json(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    report = {
        "task": "ecommerce",
        "overall_score": 85.5,
        "recommendations": ["Improve risk mitigation."],
    }

    path = save_quality_report("task1_quality.json", report)

    assert path.exists()
    assert path.name == "task1_quality.json"

    saved_data = json.loads(path.read_text(encoding="utf-8"))

    assert saved_data == report


def test_quality_report_creates_reports_directory(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    save_quality_report(
        "task1_quality.json",
        {"overall_score": 90},
    )

    assert (tmp_path / "reports").is_dir()


def test_quality_report_preserves_unicode(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    report = {
        "recommendations": ["Improve सुरक्षा and data protection."],
    }

    path = save_quality_report("task1_quality.json", report)

    content = path.read_text(encoding="utf-8")

    assert "सुरक्षा" in content
    assert json.loads(content) == report


def test_display_quality_summary(capsys):
    data = Task1EcommerceOutput.model_construct(
        feasibility_analysis="E-commerce inventory " * 50,
        examples=[],
        risks=[],
        mitigations=[],
        final_conclusion="E-commerce " * 40,
    )

    evaluation = QualityEvaluator().evaluate(data)

    display_quality_summary(evaluation)

    output = capsys.readouterr().out

    assert "QUALITY EVALUATION" in output
    assert "Overall Score" in output
    assert "Completeness" in output
    assert "Recommendations" in output


def test_main_saves_all_reports_for_ecommerce(
    tmp_path, monkeypatch, capsys
):
    monkeypatch.chdir(tmp_path)

    responses = iter(["1", ""])
    monkeypatch.setattr(
        "builtins.input",
        lambda prompt="": next(responses),
    )

    fake_result = Task1EcommerceOutput.model_construct(
        feasibility_analysis="E-commerce inventory " * 50,
        examples=[],
        risks=[],
        mitigations=[],
        final_conclusion="E-commerce " * 40,
    )

    fake_chain = MagicMock()
    fake_chain.run.return_value = fake_result

    monkeypatch.setattr(app, "EcommerceChain", lambda: fake_chain)

    app.main()

    assert (tmp_path / "reports/task1_ecommerce.md").exists()
    assert (tmp_path / "reports/task1_quality.json").exists()
    assert (tmp_path / "outputs/task1.txt").exists()

    output = capsys.readouterr().out

    assert "QUALITY EVALUATION" in output
    assert "AI ANALYSIS" in output

    fake_chain.run.assert_called_once()


def test_main_continues_when_quality_evaluation_fails(
    tmp_path, monkeypatch, capsys
):
    monkeypatch.chdir(tmp_path)

    responses = iter(["1", ""])
    monkeypatch.setattr(
        "builtins.input",
        lambda prompt="": next(responses),
    )

    fake_result = Task1EcommerceOutput.model_construct(
        feasibility_analysis="E-commerce inventory " * 50,
        examples=[],
        risks=[],
        mitigations=[],
        final_conclusion="E-commerce " * 40,
    )

    fake_chain = MagicMock()
    fake_chain.run.return_value = fake_result

    monkeypatch.setattr(app, "EcommerceChain", lambda: fake_chain)

    evaluator = MagicMock()
    evaluator.evaluate.side_effect = RuntimeError(
        "Evaluation unavailable"
    )

    monkeypatch.setattr(app, "QualityEvaluator", lambda: evaluator)

    app.main()

    assert (tmp_path / "reports/task1_ecommerce.md").exists()
    assert (tmp_path / "outputs/task1.txt").exists()
    assert not (tmp_path / "reports/task1_quality.json").exists()

    output = capsys.readouterr().out

    assert "Quality evaluation could not be completed" in output
    assert "AI ANALYSIS" in output
