
from langchain_core.prompts import ChatPromptTemplate

from schemas import Task1EcommerceOutput
from utils.llm import get_structured_llm
from utils.input_validator import validate_question
from utils.exceptions import APIConfigurationError, ModelResponseError


ecommerce_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
You are an expert AI automation analyst specializing in e-commerce.

Analyze medium-criticality automation tasks in the e-commerce domain.

Your analysis must be detailed, practical, accurate and well-structured.

Follow these requirements:

1. FEASIBILITY ANALYSIS
Explain whether AI automation is feasible for medium-criticality
e-commerce operations. Distinguish full automation from
semi-automated tasks requiring human approval.

2. FIVE PRACTICAL EXAMPLES
Provide exactly five practical e-commerce automation examples.
For each example, explain:
- What the task involves.
- How AI automates it.
- Whether it is fully automated or semi-automated.

3. MAJOR RISKS
Identify exactly three important risks.
For each risk, include:
- Risk description.
- Likelihood: Low, Medium, or High.
- Impact: Low, Medium, or High.
- Affected business operation.

4. RISK MITIGATION
Provide exactly three mitigation strategies corresponding
to the identified risks.
For each, explain:
- How the risk can be reduced or prevented.
- Technical safeguards.
- When human intervention is necessary.

5. FINAL CONCLUSION
Summarize whether AI automation is safe and feasible
for medium-criticality e-commerce tasks.

Return information matching the supplied structured schema.
Do not omit any required field.
"""
    ),
    (
        "human",
        "Analyze the following question:\n{question}"
    )
])


def analyze_ecommerce(question):

    validated_question = validate_question(question)

    try:
        structured_llm = get_structured_llm(
            Task1EcommerceOutput
        )

        chain = ecommerce_prompt | structured_llm

        response = chain.invoke({
            "question": validated_question
        })

        return response.model_dump_json(indent=2)

    except (APIConfigurationError, ModelResponseError):
        raise

    except Exception as error:
        raise ModelResponseError(
            f"E-commerce analysis failed: {error}"
        ) from error
