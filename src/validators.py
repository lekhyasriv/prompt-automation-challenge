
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

    Matching is case-insensitive. The term 'e-commerce' is
    normalized to 'ecommerce'. Multi-word keywords use
    substring matching, while single-word keywords use
    Unicode-aware word extraction.

    This is a basic keyword filter, not a semantic
    relevance classifier.
    """

    if task not in TASK_KEYWORDS:
        raise ValueError(f"Unknown task category: {task}")

    if not isinstance(query, str) or not query.strip():
        raise InputValidationError("Query must be a non-empty string.")

    normalized_query = query.casefold().replace("e-commerce", "ecommerce")
    words = set(re.findall(r"[^\W\d_]+", normalized_query, flags=re.UNICODE))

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
