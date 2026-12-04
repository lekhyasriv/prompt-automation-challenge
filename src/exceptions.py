
"""
Custom exception hierarchy for the Prompt Automation Challenge.

All application-specific exceptions inherit from
PromptAutomationError, allowing callers to catch application
errors through a single parent exception.
"""


class PromptAutomationError(Exception):
    """
    Base exception for all application-specific errors.

    Catch this exception to handle any expected application error
    without catching unrelated Python exceptions.
    """


class MissingAPIKeyError(PromptAutomationError):
    """
    Raised when the required Gemini API key is missing or invalid.

    This exception indicates that the application cannot
    initialize the Gemini language model.
    """


class InputValidationError(PromptAutomationError):
    """
    Raised when user input fails validation or security checks.

    Examples include empty input, unsupported input length,
    prompt injection attempts, and task-irrelevant queries.
    """


class LLMExecutionError(PromptAutomationError):
    """
    Raised when language model execution or output validation fails.

    This may occur after API retries or when the model returns
    an invalid response that cannot satisfy the expected schema.
    """
