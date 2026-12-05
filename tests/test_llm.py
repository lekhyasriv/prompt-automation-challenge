
from pydantic import BaseModel
from types import SimpleNamespace

import pytest
from google.genai.errors import ClientError, ServerError
from langchain_core.runnables import RunnableLambda

from src.exceptions import MissingAPIKeyError
from src.llm import (
    _get_positive_float_env,
    _invoke_with_retries,
    _is_retryable_error,
    get_api_key,
)


# ---------------------------------------------------------
# API KEY VALIDATION
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "api_key",
    [
        "",
        "   ",
        "your_google_gemini_api_key",
        "your_gemini_api_key_here",
        "paste_your_actual_key_here",
    ],
)
def test_invalid_api_keys_are_rejected(monkeypatch, api_key):
    monkeypatch.setenv("GOOGLE_API_KEY", api_key)

    with pytest.raises(MissingAPIKeyError):
        get_api_key()


def test_valid_api_key_is_returned(monkeypatch):
    monkeypatch.setenv("GOOGLE_API_KEY", "valid-test-api-key")

    assert get_api_key() == "valid-test-api-key"


def test_api_key_is_stripped(monkeypatch):
    monkeypatch.setenv("GOOGLE_API_KEY", "  valid-test-api-key  ")

    assert get_api_key() == "valid-test-api-key"


# ---------------------------------------------------------
# RETRY CLASSIFICATION
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "error",
    [
        TimeoutError("Request timed out"),
        ConnectionError("Connection lost"),
        ServerError(500, {"error": {"message": "Server error"}}),
        ServerError(503, {"error": {"message": "Service unavailable"}}),
        ClientError(408, {"error": {"message": "Request timeout"}}),
        ClientError(429, {"error": {"message": "Rate limited"}}),
    ],
)
def test_transient_errors_are_retryable(error):
    assert _is_retryable_error(error) is True


@pytest.mark.parametrize(
    "error",
    [
        ClientError(400, {"error": {"message": "Invalid request"}}),
        ClientError(401, {"error": {"message": "Unauthorized"}}),
        ClientError(403, {"error": {"message": "Forbidden"}}),
        ClientError(404, {"error": {"message": "Model not found"}}),
        ValueError("Invalid input"),
    ],
)
def test_permanent_errors_are_not_retryable(error):
    assert _is_retryable_error(error) is False


def test_unknown_server_status_is_not_assumed_retryable():
    error = SimpleNamespace(status=501)

    assert _is_retryable_error(error) is False


# ---------------------------------------------------------
# RETRY EXECUTION
# ---------------------------------------------------------

def test_successful_call_does_not_retry(monkeypatch):
    calls = []

    def successful_call(value):
        calls.append(value)
        return "success"

    runnable = RunnableLambda(successful_call)

    result = _invoke_with_retries(
        runnable,
        "test-input",
        max_attempts=3,
        base_delay=0,
    )

    assert result == "success"
    assert len(calls) == 1


def test_transient_failure_is_retried(monkeypatch):
    calls = []

    def unstable_call(value):
        calls.append(value)

        if len(calls) < 3:
            raise ConnectionError("Temporary network failure")

        return "recovered"

    monkeypatch.setattr("src.llm.time.sleep", lambda _: None)

    runnable = RunnableLambda(unstable_call)

    result = _invoke_with_retries(
        runnable,
        "test-input",
        max_attempts=3,
        base_delay=0,
    )

    assert result == "recovered"
    assert len(calls) == 3


def test_permanent_failure_is_not_retried(monkeypatch):
    calls = []

    def failing_call(value):
        calls.append(value)
        raise ClientError(
            401,
            {"error": {"message": "Unauthorized"}},
        )

    monkeypatch.setattr("src.llm.time.sleep", lambda _: None)

    runnable = RunnableLambda(failing_call)

    with pytest.raises(ClientError):
        _invoke_with_retries(
            runnable,
            "test-input",
            max_attempts=3,
            base_delay=0,
        )

    assert len(calls) == 1


def test_retries_stop_after_maximum_attempts(monkeypatch):
    calls = []

    def always_fails(value):
        calls.append(value)
        raise ConnectionError("Network unavailable")

    monkeypatch.setattr("src.llm.time.sleep", lambda _: None)

    runnable = RunnableLambda(always_fails)

    with pytest.raises(ConnectionError):
        _invoke_with_retries(
            runnable,
            "test-input",
            max_attempts=3,
            base_delay=0,
        )

    assert len(calls) == 3


def test_original_exception_is_preserved_after_retries(monkeypatch):
    original_error = ConnectionError("Original network failure")

    def failing_call(value):
        raise original_error

    monkeypatch.setattr("src.llm.time.sleep", lambda _: None)

    runnable = RunnableLambda(failing_call)

    with pytest.raises(ConnectionError) as exc_info:
        _invoke_with_retries(
            runnable,
            "test-input",
            max_attempts=2,
            base_delay=0,
        )

    assert exc_info.value is original_error


def test_invalid_retry_configuration_is_rejected():
    runnable = RunnableLambda(lambda value: "success")

    with pytest.raises(ValueError):
        _invoke_with_retries(
            runnable,
            "test-input",
            max_attempts=0,
            base_delay=0,
        )


class SampleOutput(BaseModel):
    answer: str


class FakeGeminiModel:
    def __init__(self, model_name, **kwargs):
        self.model_name = model_name
        self.calls = 0
        self.schema = None

    def with_structured_output(self, schema):
        self.schema = schema
        return self

    def invoke(self, input_data, config=None):
        self.calls += 1

        if self.model_name == "primary-model":
            raise ServerError(
                503,
                {"error": {"message": "Primary unavailable"}},
            )

        return "fallback-success"


def test_fallback_activates_after_primary_retries(
    monkeypatch,
):
    from src import llm

    monkeypatch.setenv("GOOGLE_API_KEY", "test-api-key")
    monkeypatch.setenv("GEMINI_MODEL", "primary-model")
    monkeypatch.setenv("FALLBACK_MODEL", "fallback-model")
    monkeypatch.setattr("src.llm.time.sleep", lambda _: None)

    models = {}

    def fake_model_factory(model, **kwargs):
        instance = FakeGeminiModel(model, **kwargs)
        models[model] = instance
        return instance

    monkeypatch.setattr(
        llm,
        "ChatGoogleGenerativeAI",
        fake_model_factory,
    )

    runnable = llm.get_gemini_llm()
    result = runnable.invoke("test")

    assert result == "fallback-success"
    assert models["primary-model"].calls == 2
    assert models["fallback-model"].calls == 1


def test_fallback_is_not_used_for_permanent_errors(
    monkeypatch,
):
    from src import llm

    monkeypatch.setenv("GOOGLE_API_KEY", "test-api-key")
    monkeypatch.setenv("GEMINI_MODEL", "primary-model")
    monkeypatch.setenv("FALLBACK_MODEL", "fallback-model")

    models = {}

    class PermanentFailureModel(FakeGeminiModel):
        def invoke(self, input_data, config=None):
            self.calls += 1
            raise ClientError(
                401,
                {"error": {"message": "Unauthorized"}},
            )

    def fake_model_factory(model, **kwargs):
        instance = PermanentFailureModel(model, **kwargs)
        models[model] = instance
        return instance

    monkeypatch.setattr(
        llm,
        "ChatGoogleGenerativeAI",
        fake_model_factory,
    )

    runnable = llm.get_gemini_llm()

    with pytest.raises(ClientError):
        runnable.invoke("test")

    assert models["primary-model"].calls == 1
    assert models["fallback-model"].calls == 0


def test_fallback_is_not_created_when_models_are_identical(
    monkeypatch,
):
    from src import llm

    monkeypatch.setenv("GOOGLE_API_KEY", "test-api-key")
    monkeypatch.setenv("GEMINI_MODEL", "same-model")
    monkeypatch.setenv("FALLBACK_MODEL", "same-model")

    created_models = []

    def fake_model_factory(model, **kwargs):
        created_models.append(model)
        return FakeGeminiModel(model, **kwargs)

    monkeypatch.setattr(
        llm,
        "ChatGoogleGenerativeAI",
        fake_model_factory,
    )

    llm.get_gemini_llm()

    assert created_models == ["same-model"]


def test_structured_output_schema_is_applied_to_both_models(
    monkeypatch,
):
    from src import llm

    monkeypatch.setenv("GOOGLE_API_KEY", "test-api-key")
    monkeypatch.setenv("GEMINI_MODEL", "primary-model")
    monkeypatch.setenv("FALLBACK_MODEL", "fallback-model")

    models = {}

    def fake_model_factory(model, **kwargs):
        instance = FakeGeminiModel(model, **kwargs)
        models[model] = instance
        return instance

    monkeypatch.setattr(
        llm,
        "ChatGoogleGenerativeAI",
        fake_model_factory,
    )

    llm.get_gemini_llm(schema=SampleOutput)

    assert models["primary-model"].schema is SampleOutput
    assert models["fallback-model"].schema is SampleOutput


def test_fallback_failure_preserves_primary_error_context(
    monkeypatch,
):
    from src import llm

    monkeypatch.setenv("GOOGLE_API_KEY", "test-api-key")
    monkeypatch.setenv("GEMINI_MODEL", "primary-model")
    monkeypatch.setenv("FALLBACK_MODEL", "fallback-model")
    monkeypatch.setattr("src.llm.time.sleep", lambda _: None)

    class AlwaysFailModel(FakeGeminiModel):
        def invoke(self, input_data, config=None):
            self.calls += 1
            raise ServerError(
                503,
                {"error": {"message": f"{self.model_name} unavailable"}},
            )

    def fake_model_factory(model, **kwargs):
        return AlwaysFailModel(model, **kwargs)

    monkeypatch.setattr(
        llm,
        "ChatGoogleGenerativeAI",
        fake_model_factory,
    )

    runnable = llm.get_gemini_llm()

    with pytest.raises(ServerError) as exc_info:
        runnable.invoke("test")

    assert "Primary model 'primary-model' also failed" in str(
        exc_info.value.__notes__
    )


def test_positive_float_env_uses_default_when_unset(monkeypatch):
    monkeypatch.delenv("TEST_TIMEOUT", raising=False)

    assert _get_positive_float_env("TEST_TIMEOUT", 15.0) == 15.0


def test_positive_float_env_reads_valid_value(monkeypatch):
    monkeypatch.setenv("TEST_TIMEOUT", "2.5")

    assert _get_positive_float_env("TEST_TIMEOUT", 15.0) == 2.5


@pytest.mark.parametrize(
    "value",
    ["abc", "0", "-1", "nan", "inf", "-inf"],
)
def test_positive_float_env_rejects_invalid_values(monkeypatch, value):
    monkeypatch.setenv("TEST_TIMEOUT", value)

    with pytest.raises(ValueError):
        _get_positive_float_env("TEST_TIMEOUT", 15.0)


def test_expired_deadline_prevents_runnable_invocation():
    calls = []
    runnable = RunnableLambda(lambda value: calls.append(value))

    with pytest.raises(TimeoutError):
        _invoke_with_retries(
            runnable,
            "test input",
            deadline=0,
        )

    assert calls == []
