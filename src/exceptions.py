class PromptAutomationError(Exception):
    """Base exception for the Prompt Automation Challenge."""


class MissingAPIKeyError(PromptAutomationError):
    """Raised when the Gemini API key is missing or invalid."""


class InputValidationError(PromptAutomationError):
    """Raised when user input fails validation or security checks."""


class LLMExecutionError(PromptAutomationError):
    """Raised when Gemini fails after retries and fallback handling."""
