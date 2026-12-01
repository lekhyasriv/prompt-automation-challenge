
import re

from src.exceptions import InputValidationError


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
    """Reject clearly unrelated questions for the selected task."""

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
