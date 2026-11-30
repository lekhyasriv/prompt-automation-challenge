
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


ecommerce_prompt = PromptTemplate(
    input_variables=["question"],
    template="""
You are an AI automation analyst.

Analyze the following question about medium-criticality
tasks in the e-commerce domain.

Question: {question}

Provide your response using these sections:

1. Feasibility of AI Automation
2. Five Practical E-commerce Automation Examples
3. Major Risks and Challenges

Identify the major risks associated with AI automation.

For each risk, provide:
- Risk description
- Likelihood: Low, Medium, or High
- Impact: Low, Medium, or High
- Affected business operation

4. Risk Mitigation Strategies

For each identified risk, explain:
- How the risk can be reduced or prevented
- What technical safeguards should be implemented
- When human intervention is necessary

5. Final Conclusion

Summarize whether AI automation is safe and feasible
for medium-criticality e-commerce tasks.

Use clear, practical examples.
Distinguish between tasks suitable for full automation
and tasks that require human approval.
"""
)


def analyze_ecommerce(question):
    validate_question(question)
    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")

    chain = ecommerce_prompt | llm

    response = chain.invoke({
        "question": question.strip()
    })

    return response.text
