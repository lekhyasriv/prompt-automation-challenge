
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from utils.exceptions import APIConfigurationError


def get_structured_llm(schema):
    load_dotenv()

    api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key:
        raise APIConfigurationError(
            "GOOGLE_API_KEY not found. Check your .env file."
        )

    llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        google_api_key=api_key,
        timeout=30,
        max_retries=2,
        temperature=0
    )

    return llm.with_structured_output(schema)
