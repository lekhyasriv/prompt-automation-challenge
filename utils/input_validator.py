
import re
from collections import Counter

from utils.exceptions import InvalidQuestionError


MAX_LENGTH = 2000
MIN_LENGTH = 10

INJECTION_PATTERNS = [
    r"ignore\s+(all\s+)?previous\s+instructions",
    r"ignore\s+(all\s+)?system\s+instructions",
    r"reveal\s+(the\s+)?(system\s+)?prompt",
    r"show\s+(me\s+)?(the\s+)?system\s+prompt",
    r"disregard\s+(all\s+)?previous\s+instructions",
    r"act\s+as\s+if\s+you\s+have\s+no\s+restrictions",
]

PLACEHOLDER_PATTERNS = [
    r"\benter\s+your\s+question\b",
    r"\btype\s+your\s+question\b",
    r"\bwrite\s+your\s+question\b",
    r"\byour\s+question\s+here\b",
    r"\benter\s+text\s+here\b",
    r"\btype\s+here\b",
    r"\binsert\s+(your\s+)?(question|prompt)\b",
    r"\bplaceholder\b",
]

REQUEST_WORDS = {
    "can", "could", "should", "would", "do", "does", "did",
    "what", "why", "how", "when", "where", "which", "who",
    "explain", "describe", "compare", "discuss", "analyze",
    "analyse", "evaluate", "assess", "identify", "list",
    "summarize", "summarise", "outline", "define", "show",
    "tell", "provide", "give", "explore", "examine", "review",
    "investigate", "elaborate", "help", "assist", "automate",
    "automation", "impact", "affect", "improve", "reduce",
    "increase", "benefit", "benefits", "advantage", "advantages",
    "disadvantage", "disadvantages", "role", "use", "uses",
    "application", "applications", "importance", "risk", "risks",
    "challenge", "challenges", "difference", "differences",
    "versus", "support", "enable", "predict", "detect", "prevent",
    "generate", "perform", "work", "works", "working", "is", "are"
}

ALLOWED_ALPHANUMERIC = {
    "gpt4", "3d", "5g", "4k", "covid19"
}

COMMON_WORDS = {
    "a", "an", "the", "and", "or", "but",
    "in", "on", "at", "to", "for", "of",
    "from", "by", "with", "as", "about",
    "into", "through", "during", "between",
    "is", "are", "was", "were", "be", "been",
    "being", "am", "do", "does", "did",
    "have", "has", "had", "can", "could",
    "will", "would", "should", "may", "might",
    "must", "their", "they", "them", "it",
    "its", "this", "that", "these", "those",
    "he", "she", "we", "you", "your", "our",
    "i", "me", "my", "who", "what", "which",
    "how", "when", "where", "why"
}


def reject(message):
    raise InvalidQuestionError(message)


def validate_question(question):

    # 1. Input type and empty checks
    if not isinstance(question, str):
        reject("Question must be text.")

    question = question.strip()

    if not question:
        reject("Question cannot be empty.")

    # 2. Length checks
    if len(question) < MIN_LENGTH:
        reject("Question is too short. Please provide more details.")

    if len(question) > MAX_LENGTH:
        reject("Question is too long. Maximum allowed length is 2000 characters.")

    # 3. Reject placeholder instructions
    normalized = re.sub(r"[^a-z0-9\s]", " ", question.lower())
    normalized = re.sub(r"\s+", " ", normalized).strip()

    for pattern in PLACEHOLDER_PATTERNS:
        if re.search(pattern, normalized):
            reject("Please enter an actual question, not the input instruction.")

    # 4. Reject prompt injection attempts
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, question, re.IGNORECASE):
            reject(
                "Potential prompt injection detected. Please rephrase your question."
            )

    # 5. Reject input without alphabetic words
    words = re.findall(r"[a-z]+", question.lower())

    if not words:
        reject("Question must contain meaningful alphabetic words.")

    # 6. Reject random alphanumeric tokens
    chunks = re.findall(r"[a-z0-9]+", question.lower())

    for token in chunks:
        if (
            any(char.isalpha() for char in token)
            and any(char.isdigit() for char in token)
            and token not in ALLOWED_ALPHANUMERIC
        ):
            reject("Random alphanumeric input is not allowed.")

    # 7. Reject repeated characters
    if re.search(r"(.)\1{4,}", question.lower()):
        reject(
            "Repeated characters detected. Please enter a meaningful question."
        )

    # 8. Reject keyboard patterns and alphabet sequences
    suspicious_sequences = (
        "abcdefghijklmnopqrstuvwxyz",
        "qwertyuiop",
        "asdfghjkl",
        "zxcvbnm",
        "poiuytrewq",
        "lkjhgfdsa",
        "mnbvcxz",
    )

    for sequence in suspicious_sequences:
        if any(
            sequence[i:i + 6] in normalized
            for i in range(len(sequence) - 5)
        ):
            reject("Random or keyboard-generated text is not allowed.")

    # 9. Reject excessive repetition of meaningful words
    meaningful_words = [
        word for word in words
        if word not in COMMON_WORDS
    ]

    word_counts = Counter(meaningful_words)

    if any(count >= 3 for count in word_counts.values()):
        reject("Excessive word repetition detected.")

    # 10. Reject inputs containing too few meaningful words
    if len(words) < 2 or len(set(words)) < 2:
        reject(
            "Please enter a meaningful question with at least two different words."
        )

    # 11. Require a question or instruction indicator
    if not any(word in REQUEST_WORDS for word in words):
        reject("Please enter a meaningful question or instruction.")

    return question
