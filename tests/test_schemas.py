
import pytest
from pydantic import ValidationError

from src.schemas import (
    Task1EcommerceOutput,
    Task2MedicalOutput,
    Task3QuantumOutput,
)


def test_task1_schema_accepts_valid_output(mock_t1_llm) -> None:
    result = mock_t1_llm.invoke({})
    validated = Task1EcommerceOutput.model_validate(result.model_dump())

    assert len(validated.examples) == 5
    assert len(validated.risks) == 3
    assert len(validated.mitigations) == 3


def test_task1_schema_rejects_invalid_list_length(mock_t1_llm) -> None:
    data = mock_t1_llm.invoke({}).model_dump()
    data["examples"] = data["examples"][:4]

    with pytest.raises(ValidationError):
        Task1EcommerceOutput.model_validate(data)


def test_task1_schema_rejects_excessive_list_length(mock_t1_llm) -> None:
    data = mock_t1_llm.invoke({}).model_dump()
    data["examples"].append(data["examples"][0])

    with pytest.raises(ValidationError):
        Task1EcommerceOutput.model_validate(data)


def test_task1_schema_rejects_missing_nested_field(mock_t1_llm) -> None:
    data = mock_t1_llm.invoke({}).model_dump()
    del data["examples"][0]["title"]

    with pytest.raises(ValidationError):
        Task1EcommerceOutput.model_validate(data)


def test_task1_schema_rejects_invalid_field_type(mock_t1_llm) -> None:
    data = mock_t1_llm.invoke({}).model_dump()
    data["examples"][0]["description"] = 123

    with pytest.raises(ValidationError):
        Task1EcommerceOutput.model_validate(data)


def test_task2_schema_accepts_valid_output(mock_t2_llm) -> None:
    result = mock_t2_llm.invoke({})
    validated = Task2MedicalOutput.model_validate(result.model_dump())

    assert len(validated.pros) == 5
    assert len(validated.cons) == 5


def test_task2_schema_rejects_missing_required_field(mock_t2_llm) -> None:
    data = mock_t2_llm.invoke({}).model_dump()
    del data["final_conclusion"]

    with pytest.raises(ValidationError):
        Task2MedicalOutput.model_validate(data)


def test_task2_schema_rejects_excessive_list_length(mock_t2_llm) -> None:
    data = mock_t2_llm.invoke({}).model_dump()
    data["pros"].append(data["pros"][0])

    with pytest.raises(ValidationError):
        Task2MedicalOutput.model_validate(data)


def test_task2_schema_rejects_missing_nested_field(mock_t2_llm) -> None:
    data = mock_t2_llm.invoke({}).model_dump()
    del data["pros"][0]["heading"]

    with pytest.raises(ValidationError):
        Task2MedicalOutput.model_validate(data)


def test_task2_schema_rejects_invalid_field_type(mock_t2_llm) -> None:
    data = mock_t2_llm.invoke({}).model_dump()
    data["pros"][0]["explanation"] = 123

    with pytest.raises(ValidationError):
        Task2MedicalOutput.model_validate(data)


def test_task3_schema_accepts_valid_output(mock_t3_llm) -> None:
    result = mock_t3_llm.invoke({})
    validated = Task3QuantumOutput.model_validate(result.model_dump())

    assert len(validated.ai_comparison_points) == 5
    assert len(validated.quantum_comparison_points) == 5


def test_task3_schema_rejects_invalid_list_length(mock_t3_llm) -> None:
    data = mock_t3_llm.invoke({}).model_dump()
    data["quantum_comparison_points"] = data["quantum_comparison_points"][:4]

    with pytest.raises(ValidationError):
        Task3QuantumOutput.model_validate(data)


def test_task3_schema_rejects_excessive_list_length(mock_t3_llm) -> None:
    data = mock_t3_llm.invoke({}).model_dump()
    data["ai_comparison_points"].append(data["ai_comparison_points"][0])

    with pytest.raises(ValidationError):
        Task3QuantumOutput.model_validate(data)


def test_task3_schema_rejects_missing_nested_field(mock_t3_llm) -> None:
    data = mock_t3_llm.invoke({}).model_dump()
    del data["quantum_comparison_points"][0]["explanation"]

    with pytest.raises(ValidationError):
        Task3QuantumOutput.model_validate(data)


def test_task3_schema_rejects_invalid_field_type(mock_t3_llm) -> None:
    data = mock_t3_llm.invoke({}).model_dump()
    data["ai_comparison_points"][0]["heading"] = 123

    with pytest.raises(ValidationError):
        Task3QuantumOutput.model_validate(data)
