from typing import Any

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import Runnable

from src.chains.base import BaseTaskChain
from src.prompts.task1_prompt import build_task1_prompt
from src.schemas import Task1EcommerceOutput


class EcommerceChain(BaseTaskChain[Task1EcommerceOutput]):
    task_category = "ecommerce"
    """Analyze AI automation opportunities and risks in e-commerce."""

    def __init__(self, llm: Runnable[Any, Any] | None = None) -> None:
        super().__init__(schema=Task1EcommerceOutput, llm=llm)

    def _build_prompt(self) -> ChatPromptTemplate:
        return build_task1_prompt()
