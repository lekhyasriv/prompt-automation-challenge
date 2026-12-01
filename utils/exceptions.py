
class PromptAutomationError(Exception):
    """Base exception for the Prompt Automation project."""
    pass


class InvalidQuestionError(PromptAutomationError):
    """Raised when the user enters an invalid question."""
    pass


class APIConfigurationError(PromptAutomationError):
    """Raised when API configuration is missing or invalid."""
    pass


class ModelResponseError(PromptAutomationError):
    """Raised when the AI model returns an invalid response."""
    pass


class OutputValidationError(PromptAutomationError):
    """Raised when the generated output fails validation."""
    pass


class ReportExportError(PromptAutomationError):
    """Raised when a report cannot be exported."""
    pass
