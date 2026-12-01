from typing import Any

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import Runnable

from src.chains.base import BaseTaskChain
from src.prompts.task3_prompt import build_task3_prompt
from src.schemas import Task3QuantumOutput


class QuantumChain(BaseTaskChain[Task3QuantumOutput]):
    task_category = "quantum"
    """Evaluate quantum computing feasibility and compare it with classical AI."""

    def __init__(self, llm: Runnable[Any, Any] | None = None) -> None:
        super().__init__(schema=Task3QuantumOutput, llm=llm)

    def _build_prompt(self) -> ChatPromptTemplate:
        return build_task3_prompt()
