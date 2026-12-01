# Prompt Automation Challenge

An AI-powered prompt automation system that analyzes domain-specific questions across E-commerce, Healthcare, and Quantum Computing using structured LLM outputs.

## Overview

This project uses LangChain and Google's Gemini API to generate detailed, structured analysis for three different domains. It validates user inputs, enforces structured response formats using Pydantic, validates generated outputs, and exports reports.

## Key Features

- **Three domain-specific automation tasks**
  - E-commerce automation analysis
  - Medical automation analysis
  - Traditional AI vs Quantum Computing comparison
- Structured LLM responses using Pydantic schemas.
- Prompt templates using LangChain.
- Input validation and basic prompt-injection pattern detection.
- Structured output validation.
- Custom exception handling.
- JSON and Markdown report generation.
- Unit tests using pytest.
- Gemini API integration testing.

## Tech Stack

- Python
- LangChain
- Google Gemini API
- Pydantic
- Python-dotenv
- Pytest

## Project Structure

```text
prompt-automation-challenge/
│
├── main.py
├── schemas.py
├── requirements.txt
├── .env.example
├── README.md
│
├── tasks/
│   ├── task1_ecommerce.py
│   ├── task2_medical.py
│   └── task3_quantum.py
│
├── utils/
│   ├── llm.py
│   ├── input_validator.py
│   ├── output_validator.py
│   ├── report_exporter.py
│   └── exceptions.py
│
├── tests/
│   ├── test_task1.py
│   ├── test_task2.py
│   ├── test_task3.py
│   ├── test_input_validator.py
│   ├── test_output_validator.py
│   ├── test_report_exporter.py
│   ├── test_main.py
│   └── run_integration.py
│
└── outputs/
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd prompt-automation-challenge
```

### 2. Create a virtual environment

```bash
python -m venv pe
```

Activate it:

**macOS / Linux**
```bash
source pe/bin/activate
```

**Windows**
```bash
pe\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the API key

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_gemini_api_key
```

Get an API key from [Google AI Studio](https://aistudio.google.com/apikey).

Never commit your actual `.env` file or expose your API key.

## Running the Application

Start the application:

```bash
python main.py
```

Choose one of the three available tasks and enter your question.

The application generates a structured AI response, validates the output, and exports reports.

## Testing

### Run all unit tests

```bash
python -m pytest -v
```

### Run individual task tests

```bash
python -m pytest tests/test_task1.py -v
python -m pytest tests/test_task2.py -v
python -m pytest tests/test_task3.py -v
```

### Run Gemini integration tests

```bash
python tests/run_integration.py
```

Integration tests make actual API requests and require a valid Google Gemini API key.

## Output

Generated reports are saved in the `outputs/` directory.

The application supports:
- JSON reports
- Markdown reports

The integration test script also saves task responses as text files.

## Validation and Error Handling

The project includes:

- Input length and content validation.
- Basic detection of common prompt-injection phrases.
- Pydantic-based structured response validation.
- Custom application exceptions.
- Model/API error handling.
- Validation before report export.

The prompt-injection checks are basic defensive measures and are not a complete security solution.

## Important Note

This project demonstrates AI-assisted analysis and automation. AI-generated recommendations should be reviewed by qualified professionals, especially in high-impact domains such as healthcare.

---

**Developed as part of the Prompt Automation Challenge.**
