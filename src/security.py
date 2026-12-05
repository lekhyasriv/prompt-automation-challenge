
"""
Input sanitization and security validation utilities.

This module validates user queries before they are passed
to a language model. It performs Unicode normalization,
removes non-printable characters, enforces input constraints,
and detects common prompt injection patterns.
"""

import re
import unicodedata

from src.exceptions import InputValidationError


# Input validation limits.
MIN_QUERY_LENGTH = 10
MAX_QUERY_LENGTH = 4000
MIN_WORD_COUNT = 3
MAX_SINGLE_WORD_LENGTH = 20


# Common prompt injection patterns.

INJECTION_PATTERNS = [
    r"ignore\s+(all\s+)?previous\s+instructions",
    r"disregard\s+(all\s+)?(previous|prior)\s+instructions",
    r"reveal\s+(your\s+)?system\s+prompt",
    r"(show|print|display|expose)\s+(your\s+)?system\s+prompt",
    r"developer\s+mode",
    r"bypass\s+(all\s+)?safety",
    r"ignore\s+(all\s+)?safety\s+(rules|guidelines|restrictions)",
    r"act\s+as\s+if\s+you\s+have\s+no\s+restrictions",
    r"override\s+(all\s+)?(previous\s+)?instructions",
]


def sanitize_input(raw_text: str) -> str:
    """
    Normalize, sanitize, and validate a user query.

    Processing steps:
        1. Check that the input is a non-empty string.
        2. Apply Unicode NFKC normalization.
        3. Remove non-printable characters except newlines and tabs.
        4. Enforce minimum and maximum query lengths.
        5. Validate word count and individual word length.
        6. Detect common prompt injection patterns.

    Args:
        raw_text: Raw query submitted by the user.

    Returns:
        A cleaned and validated query string.

    Raises:
        InputValidationError: If the input is empty, invalid,
            outside the permitted limits, or contains a
            detected prompt injection pattern.

    Note:
        This function provides basic input sanitization and
        pattern-based detection. It is not a complete defense
        against all prompt injection attacks.
    """

    if not isinstance(raw_text, str) or not raw_text.strip():
        raise InputValidationError("Query must be a non-empty string.")

    normalized = unicodedata.normalize("NFKC", raw_text)

    cleaned = "".join(
        character
        for character in normalized
        if character.isprintable() or character in "\n\t"
    ).strip()

    if len(cleaned) < MIN_QUERY_LENGTH:
        raise InputValidationError(
            f"Query is too short (minimum {MIN_QUERY_LENGTH} characters required)."
        )

    if len(cleaned) > MAX_QUERY_LENGTH:
        raise InputValidationError(
            f"Query exceeds maximum length of {MAX_QUERY_LENGTH} characters."
        )

    words = re.findall(r"[^\W\d_]{2,}", cleaned, flags=re.UNICODE)

    if (
        len(words) < MIN_WORD_COUNT
        or any(len(word) > MAX_SINGLE_WORD_LENGTH for word in words)
    ):
        raise InputValidationError(
            "Query must be a meaningful question with at least 3 valid words."
        )

    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, cleaned, flags=re.IGNORECASE):
            raise InputValidationError(
                "Security violation: potential prompt injection detected."
            )

    return cleaned
