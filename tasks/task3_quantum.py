
from langchain_core.prompts import ChatPromptTemplate

from schemas import Task3QuantumOutput
from utils.llm import get_structured_llm
from utils.input_validator import validate_question
from utils.exceptions import APIConfigurationError, ModelResponseError


quantum_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
You are an expert AI and Quantum Computing analyst.

Compare traditional AI and Quantum Computing for automation
across different criticality levels.

Provide a detailed, technically accurate and practical analysis.

1. INTRODUCTION
Explain traditional AI and Quantum Computing.
Describe their fundamental differences and automation potential.

2. LOW-CRITICALITY TASKS
Provide exactly five comparison points.
Discuss:
- Traditional AI applications.
- Potential Quantum Computing applications.
- Practical examples.
- Suitability of each approach.

3. MEDIUM-CRITICALITY TASKS
Provide exactly five comparison points.
Discuss:
- Traditional AI capabilities.
- Quantum Computing possibilities.
- Practical applications.
- Reliability and limitations.

4. HIGH-CRITICALITY TASKS
Provide exactly five comparison points.
Discuss:
- Traditional AI capabilities.
- Quantum Computing possibilities.
- Safety and reliability requirements.
- Human oversight and operational limitations.

5. RISKS AND CHALLENGES
Provide exactly three important risks or challenges.
Cover technical limitations, reliability, security,
computational requirements or accessibility.

Each point must have a heading and a detailed explanation.

6. FINAL CONCLUSION
Explain whether Quantum Computing can replace traditional AI
or whether both technologies are more likely to complement
each other in future automation systems.

Avoid unsupported claims.
Clearly distinguish current capabilities from future possibilities.

Return information matching the supplied structured schema.
Do not omit any required field.
"""
    ),
    (
        "human",
        "Analyze the following question:\n{question}"
    )
])


def analyze_quantum(question):

    validated_question = validate_question(question)

    try:
        structured_llm = get_structured_llm(
            Task3QuantumOutput
        )

        chain = quantum_prompt | structured_llm

        response = chain.invoke({
            "question": validated_question
        })

        return response.model_dump_json(indent=2)

    except (APIConfigurationError, ModelResponseError):
        raise

    except Exception as error:
        raise ModelResponseError(
            f"Quantum analysis failed: {error}"
        ) from error
