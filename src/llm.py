
import math
import os
import random
import time
from typing import Any, Type, TypeVar

import httpx
from dotenv import load_dotenv
from google.genai.errors import APIError
from langchain_core.runnables import (
    Runnable,
    RunnableConfig,
    RunnableLambda,
)
from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel

from src.exceptions import MissingAPIKeyError


load_dotenv()

T = TypeVar("T", bound=BaseModel)


RETRYABLE_STATUS_CODES = {
    408,
    429,
    500,
    502,
    503,
    504,
}

FALLBACK_ELIGIBLE_STATUS_CODES = RETRYABLE_STATUS_CODES | {404}

DEFAULT_MAX_ATTEMPTS = 2
DEFAULT_BASE_DELAY = 0.5
MAX_BACKOFF_DELAY = 2.0

DEFAULT_MODEL_TIMEOUT = 15.0
DEFAULT_REQUEST_TIMEOUT = 45.0


def _get_positive_float_env(name: str, default: float) -> float:
    """Read a positive finite floating-point environment setting."""

    raw_value = os.getenv(name)

    if raw_value is None or not raw_value.strip():
        return default

    try:
        value = float(raw_value)
    except ValueError as exc:
        raise ValueError(
            f"{name} must be a positive finite number"
        ) from exc

    if not math.isfinite(value) or value <= 0:
        raise ValueError(
            f"{name} must be a positive finite number"
        )

    return value


def get_api_key() -> str:
    """Retrieve and validate the Gemini API key."""

    api_key = os.getenv("GOOGLE_API_KEY", "").strip()

    placeholders = {
        "your_google_gemini_api_key",
        "your_gemini_api_key_here",
        "paste_your_actual_key_here",
    }

    if not api_key or api_key.lower() in placeholders:
        raise MissingAPIKeyError(
            "GOOGLE_API_KEY is missing or contains a placeholder. "
            "Configure it in the .env file."
        )

    return api_key


def _get_status_code(error: Exception) -> int | None:
    """Extract an HTTP status code from an API exception."""

    status = getattr(error, "status", None)

    if status is None:
        status = getattr(error, "code", None)

    try:
        return int(status) if status is not None else None
    except (TypeError, ValueError):
        return None


def _is_network_error(error: Exception) -> bool:
    """Identify temporary network and timeout failures."""

    return isinstance(
        error,
        (
            TimeoutError,
            ConnectionError,
            httpx.TimeoutException,
            httpx.NetworkError,
            httpx.RemoteProtocolError,
        ),
    )


def _is_retryable_error(error: Exception) -> bool:
    """Determine whether an exception represents a temporary failure."""

    if _is_network_error(error):
        return True

    if isinstance(error, APIError):
        return _get_status_code(error) in RETRYABLE_STATUS_CODES

    return False


def _invoke_with_retries(
    runnable: Runnable[Any, Any],
    input_data: Any,
    max_attempts: int = DEFAULT_MAX_ATTEMPTS,
    base_delay: float = DEFAULT_BASE_DELAY,
    config: RunnableConfig | None = None,
    deadline: float | None = None,
) -> Any:
    """
    Execute a runnable with selective retries and exponential backoff.

    A shared monotonic deadline prevents starting additional attempts
    after the configured request budget has expired.
    """

    if (
        isinstance(max_attempts, bool)
        or not isinstance(max_attempts, int)
        or max_attempts < 1
    ):
        raise ValueError("max_attempts must be a positive integer")

    if (
        isinstance(base_delay, bool)
        or not isinstance(base_delay, (int, float))
        or not math.isfinite(base_delay)
        or base_delay < 0
    ):
        raise ValueError(
            "base_delay must be a finite non-negative number"
        )

    last_error = None

    for attempt in range(1, max_attempts + 1):
        if deadline is not None and time.monotonic() >= deadline:
            if last_error is not None:
                last_error.add_note(
                    "The request time budget expired before another "
                    "attempt could start."
                )
                raise last_error

            raise TimeoutError(
                "The overall LLM request time budget has expired."
            )

        try:
            if config is None:
                return runnable.invoke(input_data)

            return runnable.invoke(input_data, config=config)

        except Exception as error:
            last_error = error

            if (
                attempt == max_attempts
                or not _is_retryable_error(error)
            ):
                raise

            exponential_delay = min(
                base_delay * (2 ** (attempt - 1)),
                MAX_BACKOFF_DELAY,
            )

            jittered_delay = random.uniform(
                0,
                exponential_delay,
            )

            if deadline is not None:
                remaining = deadline - time.monotonic()

                if remaining <= 0:
                    error.add_note(
                        "The request time budget expired before retry."
                    )
                    raise

                if jittered_delay >= remaining:
                    time.sleep(remaining)
                    error.add_note(
                        "The request time budget expired during "
                        "retry backoff."
                    )
                    raise

            if jittered_delay > 0:
                time.sleep(jittered_delay)

    raise RuntimeError("Unexpected retry execution state")


def _should_use_fallback(error: Exception) -> bool:
    """Check whether switching to the fallback model is appropriate."""

    if _is_network_error(error):
        return True

    if isinstance(error, APIError):
        return _get_status_code(error) in FALLBACK_ELIGIBLE_STATUS_CODES

    return False


def get_gemini_llm(
    schema: Type[T] | None = None,
) -> Runnable[Any, Any]:
    """
    Create a resilient Gemini runnable with optional structured output
    and an independently configured fallback model.
    """

    api_key = get_api_key()

    primary_model = os.getenv(
        "GEMINI_MODEL",
        "gemini-3.5-flash-lite",
    ).strip()

    fallback_model = os.getenv(
        "FALLBACK_MODEL",
        "",
    ).strip()

    if not primary_model:
        raise ValueError("GEMINI_MODEL cannot be empty")

    if fallback_model == primary_model:
        fallback_model = ""

    model_timeout = _get_positive_float_env(
        "GEMINI_TIMEOUT_SECONDS",
        DEFAULT_MODEL_TIMEOUT,
    )

    request_timeout = _get_positive_float_env(
        "LLM_REQUEST_TIMEOUT_SECONDS",
        DEFAULT_REQUEST_TIMEOUT,
    )

    def create_model(model_name: str) -> Runnable[Any, Any]:
        model = ChatGoogleGenerativeAI(
            model=model_name,
            google_api_key=api_key,
            max_retries=0,
            timeout=model_timeout,
        )

        if schema is not None:
            return model.with_structured_output(schema)

        return model

    primary = create_model(primary_model)

    fallback = (
        create_model(fallback_model)
        if fallback_model
        else None
    )

    def resilient_invoke(
        input_data: Any,
        config: RunnableConfig,
    ) -> Any:
        deadline = time.monotonic() + request_timeout

        try:
            return _invoke_with_retries(
                primary,
                input_data,
                config=config,
                deadline=deadline,
            )

        except Exception as primary_error:
            if fallback is None or not _should_use_fallback(
                primary_error
            ):
                raise

            try:
                return _invoke_with_retries(
                    fallback,
                    input_data,
                    config=config,
                    deadline=deadline,
                )

            except Exception as fallback_error:
                fallback_error.add_note(
                    f"Primary model '{primary_model}' also failed: "
                    f"{primary_error}"
                )
                raise

    return RunnableLambda(resilient_invoke)
