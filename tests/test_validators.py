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


@pytest.mark.parametrize(
    "query, task",
    [
        ("How does e-commerce work?", "ecommerce"),
        ("Explain the role of diagnosis in healthcare.", "medical"),
        ("How does quantum entanglement work?", "quantum"),
    ],
)
def test_task_keywords_are_accepted(query, task):
    validate_task_relevance(query, task)


@pytest.mark.parametrize(
    "query, task",
    [
        ("SHOPPING trends in modern retail", "ecommerce"),
        ("MEDICAL diagnosis using technology", "medical"),
        ("QUANTUM computing applications", "quantum"),
    ],
)
def test_keyword_matching_is_case_insensitive(query, task):
    validate_task_relevance(query, task)


@pytest.mark.parametrize(
    "query, task",
    [
        ("Explain e-commerce payment systems.", "ecommerce"),
        ("Explain medical treatment methods.", "medical"),
        ("Explain quantum computing algorithms.", "quantum"),
    ],
)
def test_relevant_queries_with_multiple_keywords(query, task):
    validate_task_relevance(query, task)


@pytest.mark.parametrize(
    "query, task",
    [
        ("What is the capital of India?", "ecommerce"),
        ("Tell me about ancient history.", "medical"),
        ("Explain basic mathematics.", "quantum"),
    ],
)
def test_unusual_queries_are_rejected(query, task):
    with pytest.raises(InputValidationError):
        validate_task_relevance(query, task)


def test_ecommerce_hyphenated_keyword_is_accepted():
    validate_task_relevance(
        "How can e-commerce improve online sales?",
        "ecommerce",
    )


def test_unknown_task_category_is_rejected():
    with pytest.raises(ValueError, match="Unknown task category"):
        validate_task_relevance(
            "This is a meaningful test question",
            "unknown",
        )


def test_unknown_task_category_is_rejected_even_with_matching_keyword():
    with pytest.raises(ValueError, match="Unknown task category"):
        validate_task_relevance("How does shopping work?", "unknown")


@pytest.mark.parametrize("query", ["", "   ", None, 123, 12.5, [], {}, True])
def test_invalid_queries_are_rejected(query):
    with pytest.raises(InputValidationError):
        validate_task_relevance(query, "ecommerce")


def test_unicode_words_are_supported():
    validate_task_relevance("Café shopping online", "ecommerce")
