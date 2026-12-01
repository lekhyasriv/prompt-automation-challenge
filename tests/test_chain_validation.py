
import pytest
from langchain_core.runnables import RunnableLambda

from src.chains.ecommerce import EcommerceChain
from src.exceptions import InputValidationError


def test_unrelated_question_is_rejected_before_llm_call():
    llm_called = False

    def mock_llm(_):
        nonlocal llm_called
        llm_called = True
        return {}

    chain = EcommerceChain(llm=RunnableLambda(mock_llm))

    with pytest.raises(InputValidationError):
        chain.run("What is the capital of India?")

    assert llm_called is False
