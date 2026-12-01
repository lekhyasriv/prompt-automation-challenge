
from langchain_core.prompts import ChatPromptTemplate

from schemas import Task2MedicalOutput
from utils.llm import get_structured_llm
from utils.input_validator import validate_question
from utils.exceptions import APIConfigurationError, ModelResponseError


medical_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
You are an AI automation and healthcare technology analyst.

Analyze high-criticality tasks in the medical domain.

Your analysis must be detailed, practical, accurate and
safety-focused.

Follow these requirements:

1. FEASIBILITY ANALYSIS
Explain whether high-criticality medical tasks can be
automated safely. Distinguish between AI decision support
and fully autonomous medical decisions.

2. FIVE ADVANTAGES
Provide exactly five advantages of using AI in healthcare.
Each advantage must include a heading and practical explanation.

3. FIVE DISADVANTAGES
Provide exactly five disadvantages of using AI in healthcare.
Each disadvantage must include a heading and practical explanation.

4. RISKS
Identify exactly three major risks, such as:
- Incorrect diagnosis.
- Patient data privacy breaches.
- Biased predictions or system failures.

For each risk include:
- Risk description.
- Likelihood: Low, Medium, or High.
- Impact: Low, Medium, or High.
- Affected operation.

5. MITIGATION STRATEGIES
Provide exactly three mitigation strategies corresponding
to the identified risks.

For each strategy explain:
- Risk being addressed.
- How the risk can be reduced.
- Technical or operational safeguards.
- When human medical intervention is necessary.

6. FINAL CONCLUSION
Explain which medical tasks can be assisted or automated.
Qualified medical professionals must remain responsible
for critical medical decisions.

Use clear practical examples.
Never present AI as a replacement for qualified medical
professionals in critical decisions.
Avoid unsupported statistics.

Return information matching the supplied structured schema.
Do not omit any required field.
"""
    ),
    (
        "human",
        "Analyze the following question:\n{question}"
    )
])


def analyze_medical(question):

    validated_question = validate_question(question)

    try:
        structured_llm = get_structured_llm(
            Task2MedicalOutput
        )

        chain = medical_prompt | structured_llm

        response = chain.invoke({
            "question": validated_question
        })

        return response.model_dump_json(indent=2)

    except (APIConfigurationError, ModelResponseError):
        raise

    except Exception as error:
        raise ModelResponseError(
            f"Medical analysis failed: {error}"
        ) from error
