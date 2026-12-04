
import pytest

from src.exceptions import InputValidationError
from src.validators import validate_task_relevance


@pytest.mark.parametrize(
    "query, task",
    [
        ("How can AI improve online shopping and inventory management?", "ecommerce"),
        ("Can AI help doctors with medical diagnosis?", "medical"),
        ("Compare quantum computing with classical AI technology.", "quantum"),
    ],
)
def test_relevant_questions_are_accepted(query, task):
    validate_task_relevance(query, task)


@pytest.mark.parametrize(
    "query, task",
    [
        ("What is the capital of India?", "ecommerce"),
        ("Explain online shopping trends.", "medical"),
        ("How can hospitals improve patient care?", "quantum"),
    ],
)
def test_unrelated_questions_are_rejected(query, task):
    with pytest.raises(InputValidationError, match="does not appear to match"):
        validate_task_relevance(query, task)


def test_unknown_task_category_is_rejected():
    with pytest.raises(ValueError, match="Unknown task category"):
        validate_task_relevance("This is a meaningful test question", "unknown")
