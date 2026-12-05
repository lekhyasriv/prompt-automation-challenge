
import pytest
from pydantic import BaseModel

from src.evaluation.quality_evaluator import QualityEvaluator
from src.schemas import (
    MitigationItem,
    RiskItem,
    Task1EcommerceOutput,
    Task2MedicalOutput,
    Task3QuantumOutput,
)


@pytest.fixture
def evaluator():
    return QualityEvaluator()


def make_risk(title="Data leakage"):
    return RiskItem(
        title=title,
        description=(
            "Customer information may be exposed through insecure "
            "data processing and unauthorized access."
        ),
        likelihood="Medium",
        impact="High",
        affected_operation="Customer data management",
    )


def make_mitigation(title="Data leakage"):
    return MitigationItem(
        risk_title=title,
        reduction_prevention=(
            "Apply strict access controls and minimize collected data."
        ),
        technical_safeguards=(
            "Use encryption, access monitoring and security testing."
        ),
        human_intervention=(
            "Security teams should review incidents and investigate alerts."
        ),
    )


def test_rejects_unsupported_schema(evaluator):
    class UnsupportedOutput(BaseModel):
        content: str

    with pytest.raises(ValueError, match="Unsupported"):
        evaluator.evaluate(UnsupportedOutput(content="test"))


def test_returns_all_six_dimensions(evaluator):
    result = evaluator.evaluate(
        Task1EcommerceOutput.model_construct(
            feasibility_analysis="A " * 100,
            examples=[],
            risks=[],
            mitigations=[],
            final_conclusion="A " * 40,
        )
    )

    names = {dimension.name for dimension in result.dimensions}

    assert names == {
        "completeness",
        "depth",
        "consistency",
        "safety",
        "relevance",
        "readability",
    }


def test_weights_total_one_hundred():
    assert sum(QualityEvaluator.WEIGHTS.values()) == 100


def test_detects_unmatched_risk(evaluator):
    data = Task1EcommerceOutput.model_construct(
        feasibility_analysis="A " * 100,
        examples=[],
        risks=[make_risk()],
        mitigations=[],
        final_conclusion="A " * 40,
    )

    result = evaluator.evaluate(data)
    consistency = next(
        item for item in result.dimensions
        if item.name == "consistency"
    )

    assert consistency.score < 100
    assert any(
        "No matching mitigation" in finding.message
        for finding in consistency.findings
    )


def test_detects_unknown_mitigation(evaluator):
    data = Task1EcommerceOutput.model_construct(
        feasibility_analysis="A " * 100,
        examples=[],
        risks=[make_risk()],
        mitigations=[make_mitigation("Unknown risk")],
        final_conclusion="A " * 40,
    )

    result = evaluator.evaluate(data)
    consistency = next(
        item for item in result.dimensions
        if item.name == "consistency"
    )

    assert any(
        "unknown risk" in finding.message
        for finding in consistency.findings
    )


def test_detects_missing_medical_safety_concepts(evaluator):
    data = Task2MedicalOutput.model_construct(
        is_possible_and_safe="Medical AI " * 100,
        pros=[],
        cons=[],
        risks=[],
        mitigations=[],
        final_conclusion="Medical AI " * 40,
    )

    result = evaluator.evaluate(data)
    safety = next(
        item for item in result.dimensions
        if item.name == "safety"
    )

    assert safety.score < 100


def test_score_is_within_valid_range(evaluator):
    data = Task3QuantumOutput.model_construct(
        introduction="Quantum computing " * 50,
        low_criticality_feasibility="Quantum " * 30,
        medium_criticality_feasibility="Quantum " * 30,
        high_criticality_feasibility="Quantum " * 30,
        ai_comparison_points=[],
        quantum_comparison_points=[],
        risks=[],
        mitigations=[],
        final_conclusion="Quantum " * 40,
    )

    result = evaluator.evaluate(data)

    assert 0 <= result.overall_score <= 100


def test_evaluation_report_is_json_serializable(evaluator):
    data = Task1EcommerceOutput.model_construct(
        feasibility_analysis="E-commerce inventory " * 50,
        examples=[],
        risks=[],
        mitigations=[],
        final_conclusion="E-commerce " * 40,
    )

    result = evaluator.evaluate(data)
    report = result.to_dict()

    assert report["task"] == "ecommerce"
    assert "overall_score" in report
    assert "recommendations" in report


def test_severity_deductions_are_applied_consistently(evaluator):
    data = Task1EcommerceOutput.model_construct(
        feasibility_analysis="A " * 100,
        examples=[],
        risks=[make_risk()],
        mitigations=[],
        final_conclusion="A " * 40,
    )

    result = evaluator.evaluate(data)

    for dimension in result.dimensions:
        expected_score = max(
            0,
            100 - sum(
                finding.deduction
                for finding in dimension.findings
            ),
        )

        assert dimension.score == pytest.approx(expected_score)

        for finding in dimension.findings:
            assert finding.severity in evaluator.SEVERITY_DEDUCTIONS
            assert finding.deduction == evaluator.SEVERITY_DEDUCTIONS[
                finding.severity
            ]


def test_overall_score_uses_weighted_dimensions(evaluator):
    data = Task1EcommerceOutput.model_construct(
        feasibility_analysis="E-commerce inventory " * 50,
        examples=[],
        risks=[make_risk()],
        mitigations=[],
        final_conclusion="E-commerce " * 40,
    )

    result = evaluator.evaluate(data)

    expected_score = sum(
        dimension.score * dimension.weight / 100
        for dimension in result.dimensions
    )

    assert result.overall_score == pytest.approx(expected_score)


def test_detects_duplicate_risk_titles(evaluator):
    data = Task1EcommerceOutput.model_construct(
        feasibility_analysis="E-commerce inventory " * 50,
        examples=[],
        risks=[
            make_risk("Data leakage"),
            make_risk("Data leakage"),
        ],
        mitigations=[
            make_mitigation("Data leakage"),
        ],
        final_conclusion="E-commerce " * 40,
    )

    result = evaluator.evaluate(data)

    consistency = next(
        item for item in result.dimensions
        if item.name == "consistency"
    )

    assert any(
        "duplicate" in finding.message.lower()
        for finding in consistency.findings
    )


def test_json_report_preserves_finding_details(evaluator):
    data = Task1EcommerceOutput.model_construct(
        feasibility_analysis="E-commerce inventory " * 50,
        examples=[],
        risks=[make_risk()],
        mitigations=[],
        final_conclusion="E-commerce " * 40,
    )

    result = evaluator.evaluate(data)
    report = result.to_dict()

    consistency = next(
        item for item in report["dimensions"]
        if item["name"] == "consistency"
    )

    finding = consistency["findings"][0]

    assert finding["message"]
    assert finding["severity"] in evaluator.SEVERITY_DEDUCTIONS
    assert finding["deduction"] > 0
    assert "evidence" in finding

    assert isinstance(finding["evidence"], str)


def test_consistency_handles_invalid_risk_entries(evaluator):
    data = Task1EcommerceOutput.model_construct(
        feasibility_analysis="E-commerce inventory " * 50,
        examples=[],
        risks=["invalid risk", None],
        mitigations=["invalid mitigation"],
        final_conclusion="E-commerce " * 40,
    )

    result = evaluator.evaluate(data)

    consistency = next(
        item for item in result.dimensions
        if item.name == "consistency"
    )

    assert any(
        "is invalid" in finding.message
        for finding in consistency.findings
    )


def test_consistency_handles_invalid_risk_attributes(evaluator):
    data = Task1EcommerceOutput.model_construct(
        feasibility_analysis="E-commerce inventory " * 50,
        examples=[],
        risks=[
            {
                "title": "Data leakage",
                "likelihood": None,
                "impact": 123,
            }
        ],
        mitigations=[],
        final_conclusion="E-commerce " * 40,
    )

    result = evaluator.evaluate(data)

    consistency = next(
        item for item in result.dimensions
        if item.name == "consistency"
    )

    assert sum(
        "Invalid" in finding.message
        for finding in consistency.findings
    ) == 2


def test_completeness_detects_whitespace_fields(evaluator):
    findings = evaluator._check_completeness({
        "description": "   ",
    })

    assert any(
        "description" in finding.message
        for finding in findings
    )


def test_completeness_detects_empty_list_entries(evaluator):
    findings = evaluator._check_completeness({
        "examples": ["Valid example", "   ", None],
    })

    assert any(
        "contains empty entries" in finding.message
        for finding in findings
    )


def test_readability_detects_repeated_sentences(evaluator):
    repeated = (
        "Automated systems require continuous human oversight "
        "to maintain reliable and safe operational performance."
    )

    findings = evaluator._check_readability({
        "section_one": repeated,
        "section_two": repeated,
    })

    assert any(
        "Repeated sentence detected" in finding.message
        for finding in findings
    )


def test_readability_ignores_different_sentences(evaluator):
    findings = evaluator._check_readability({
        "section_one": (
            "Automated systems require continuous human oversight "
            "to maintain reliable and safe operational performance."
        ),
        "section_two": (
            "Inventory forecasting improves demand planning "
            "and supports better decisions across retail operations."
        ),
    })

    assert not any(
        "Repeated sentence detected" in finding.message
        for finding in findings
    )
