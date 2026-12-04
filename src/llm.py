import os
from typing import Any, Type, TypeVar

from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_core.runnables import Runnable
from langchain_google_genai import ChatGoogleGenerativeAI

from src.exceptions import MissingAPIKeyError


load_dotenv()

T = TypeVar("T", bound=BaseModel)


def get_api_key() -> str:
    """Retrieve and validate the Gemini API key."""

    api_key = os.getenv("GOOGLE_API_KEY", "").strip()

    if not api_key or api_key in {
        "your_google_gemini_api_key",
        "your_gemini_api_key_here",
        "paste_your_actual_key_here",
    }:
        raise MissingAPIKeyError(
            "GOOGLE_API_KEY is missing or contains a placeholder. "
            "Configure it in the .env file."
        )

    return api_key


def get_gemini_llm(
    schema: Type[T] | None = None,
) -> Runnable[Any, Any]:
    """Create a Gemini model with retries, fallback and optional structured output."""

    api_key = get_api_key()

    primary_model = os.getenv(
        "GEMINI_MODEL", "gemini-3.5-flash-lite"
    )
    fallback_model = os.getenv(
        "FALLBACK_MODEL", "gemini-3.5-flash-lite"
    )

    primary_base = ChatGoogleGenerativeAI(
        model=primary_model,
        google_api_key=api_key,
        max_retries=0,
        timeout=20,
    )

    fallback_base = ChatGoogleGenerativeAI(
        model=fallback_model,
        google_api_key=api_key,
        max_retries=0,
        timeout=20,
    )

    if schema is not None:
        primary = primary_base.with_structured_output(schema)
        fallback = fallback_base.with_structured_output(schema)
    else:
        primary = primary_base
        fallback = fallback_base

    return primary.with_retry(
        stop_after_attempt=2,
        wait_exponential_jitter=True,
    ).with_fallbacks([fallback])
