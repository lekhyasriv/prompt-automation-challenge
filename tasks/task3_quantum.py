
from langchain_core.prompts import PromptTemplate
from utils.llm import llm

import re


import re


def validate_question(question):

    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")

    words = re.findall(r"[a-zA-Z]+", question)

    if len(words) < 2:
        raise ValueError("Please enter a meaningful question.")

    placeholders = [
        "enter your question",
        "type your question",
        "your question",
        "test",
        "hello"
    ]

    normalized = question.lower().strip().rstrip("?.!")

    if normalized in placeholders:
        raise ValueError("Please enter a meaningful question.")

    return True


quantum_prompt = PromptTemplate(
    input_variables=["question"],
    template="""
You are a technology analyst specializing in Artificial
Intelligence and Quantum Computing.

Analyze the following question:

Question: {question}

Compare traditional AI technologies with Quantum Computing
for automating tasks across three criticality levels.

Provide your response using these sections:

1. Introduction
Explain Artificial Intelligence and Quantum Computing
and their fundamental differences in automation.

2. Low-Criticality Tasks
Provide exactly five comparison points between AI and
Quantum Computing.
Include practical examples and explain which technology
is more suitable.

3. Medium-Criticality Tasks
Provide exactly five comparison points between AI and
Quantum Computing.
Include practical examples and explain which technology
is more suitable.

4. High-Criticality Tasks
Provide exactly five comparison points between AI and
Quantum Computing.
Include practical examples and explain the limitations
and safety concerns of both technologies.

5. Risks and Challenges
Discuss technical limitations, reliability, security,
computational requirements and practical accessibility.

6. Final Conclusion
Explain whether Quantum Computing can replace AI,
complement AI, or serve different purposes in automation.

Important Instructions:
- Do not claim that Quantum Computing is automatically
  better or faster than AI.
- Distinguish existing capabilities from theoretical
  future possibilities.
- Explain that quantum computers are not general-purpose
  replacements for classical computers.
- Use clear and practical examples.
"""
)


def analyze_quantum(question):
    validate_question(question)

    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")

    chain = quantum_prompt | llm

    response = chain.invoke({
        "question": question.strip()
    })

    content = response.content

    if isinstance(content, list):
        return "\n".join(
            block.get("text", "")
            for block in content
            if isinstance(block, dict) and block.get("type") == "text"
        )

    return content
