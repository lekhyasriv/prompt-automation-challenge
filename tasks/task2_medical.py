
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


medical_prompt = PromptTemplate(
    input_variables=["question"],
    template="""
You are an AI automation and healthcare technology analyst.

Analyze the following question about automating
high-criticality tasks in the medical domain.

Question: {question}

Provide your response using these sections:

1. Feasibility of AI Automation
Explain whether high-criticality medical tasks can be
automated safely. Distinguish between decision support
and fully autonomous medical decisions.

2. Five Advantages
Provide exactly five advantages of using AI in healthcare.
Include practical examples.

3. Five Disadvantages
Provide exactly five disadvantages of using AI in healthcare.
Include practical examples.

4. Risks and Mitigation Strategies
Identify major risks such as incorrect diagnosis,
data privacy breaches, biased predictions and system failures.
For each risk, explain:
- Risk description
- Likelihood: Low, Medium, or High
- Impact: Low, Medium, or High
- Mitigation strategy
- When human medical intervention is necessary

5. Final Conclusion
Explain which medical tasks can be assisted or automated
and why qualified medical professionals must remain involved
in critical decisions.

Use clear, practical examples.
Never present AI as a replacement for qualified medical
professionals in critical medical decisions.
Avoid unsupported statistics.
"""
)


def analyze_medical(question):
    validate_question(question)
    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")

    chain = medical_prompt | llm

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
