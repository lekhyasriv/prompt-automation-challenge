
"""
Task relevance validation utilities.

This module checks whether a user query contains keywords
associated with the selected task category.

Supported categories:
    - ecommerce
    - medical
    - quantum

The validator uses keyword matching rather than semantic
classification. It helps reject clearly unrelated queries
before they reach the language model.
"""

import re

from src.exceptions import InputValidationError


# Keywords associated with each supported task category.
TASK_KEYWORDS = {
    "ecommerce": {
        "ecommerce", "shopping", "online store", "retail",
        "product", "products", "inventory", "stock", "order",
        "orders", "checkout", "payment", "payments", "customer",
        "customers", "recommendation", "recommendations",
        "delivery", "cart", "seller", "sales", "merchant",
    },
    "medical": {
        "medical", "medicine", "healthcare", "health", "hospital",
        "patient", "patients", "doctor", "doctors", "clinical",
        "diagnosis", "diagnostic", "treatment", "surgery",
        "disease", "diseases", "prescription", "drug", "drugs",
        "radiology", "nursing",
    },
    "quantum": {
        "quantum", "qubit", "qubits", "superposition",
        "entanglement", "computing", "computer", "computers",
        "algorithm", "algorithms", "cryptography", "hardware",
        "classical", "accelerator",
    },
}


def validate_task_relevance(query: str, task: str) -> None:
    """
    Check whether a query contains keywords for the selected task.

    Args:
        query: User query to validate.
        task: Selected task category. Must be one of the
            supported keys in TASK_KEYWORDS.

    Returns:
        None if at least one relevant keyword is found.

    Raises:
        ValueError: If the supplied task category is unsupported.
        InputValidationError: If the query does not contain
            keywords associated with the selected task.

    Note:
        Matching is case-insensitive. The term 'e-commerce'
        is normalized to 'ecommerce'. Multi-word keywords are
        checked as substrings, while single-word keywords are
        checked using extracted alphabetic words.

        This is a basic keyword filter, not a semantic
        relevance classifier.
    """

    if task not in TASK_KEYWORDS:
        raise ValueError(f"Unknown task category: {task}")

    normalized_query = query.lower().replace("e-commerce", "ecommerce")
    words = set(re.findall(r"[a-z]+", normalized_query))

    keywords = TASK_KEYWORDS[task]

    if any(
        keyword in normalized_query
        for keyword in keywords
        if " " in keyword
    ):
        return

    if words.intersection(keywords):
        return

    raise InputValidationError(
        f"Your question does not appear to match the {task} task. "
        "Please enter a question related to the selected topic."
    )
