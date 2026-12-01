
from abc import ABC, abstractmethod
from typing import Any, Generic, Type, TypeVar

from pydantic import BaseModel
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import Runnable

from src.exceptions import LLMExecutionError
from src.llm import get_gemini_llm
from src.security import sanitize_input
from src.validators import validate_task_relevance


T = TypeVar("T", bound=BaseModel)


class BaseTaskChain(ABC, Generic[T]):
    """Reusable base pipeline combining input validation, prompts, and structured LLM."""

    task_category: str

    def __init__(
        self,
        schema: Type[T],
        llm: Runnable[Any, Any] | None = None,
    ) -> None:
        self.schema = schema
        self.prompt: ChatPromptTemplate = self._build_prompt()
        self.llm: Runnable[Any, Any] = llm or get_gemini_llm(schema=schema)
        self.chain: Runnable[Any, Any] = self.prompt | self.llm

    @abstractmethod
    def _build_prompt(self) -> ChatPromptTemplate:
        """Return the task-specific ChatPromptTemplate."""

    def run(self, raw_query: str) -> T:
        """Validate input, execute the chain, and return structured output."""

        clean_query = sanitize_input(raw_query)
        validate_task_relevance(clean_query, self.task_category)

        try:
            result = self.chain.invoke({"query": clean_query})

            if isinstance(result, self.schema):
                return result

            return self.schema.model_validate(result)

        except Exception as exc:
            raise LLMExecutionError(
                f"Failed to execute {self.__class__.__name__}: {exc}"
            ) from exc
