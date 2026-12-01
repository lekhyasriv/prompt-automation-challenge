from typing import Any

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import Runnable

from src.chains.base import BaseTaskChain
from src.prompts.task2_prompt import build_task2_prompt
from src.schemas import Task2MedicalOutput


class MedicalChain(BaseTaskChain[Task2MedicalOutput]):
    task_category = "medical"
    """Evaluate the feasibility and safety of AI-driven medical diagnosis."""

    def __init__(self, llm: Runnable[Any, Any] | None = None) -> None:
        super().__init__(schema=Task2MedicalOutput, llm=llm)

    def _build_prompt(self) -> ChatPromptTemplate:
        return build_task2_prompt()
