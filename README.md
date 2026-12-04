# Prompt Automation Challenge

A Python-based prompt automation system that uses Large Language Models (LLMs) to handle domain-specific tasks through structured prompts, input validation, security checks, and reliable output generation.

## Overview

The Prompt Automation Challenge is designed to demonstrate how prompt engineering can be combined with software engineering practices to build reliable AI-powered applications.

The system provides three independent tasks across different domains. Each task follows a structured processing pipeline that validates user input, applies domain-specific prompt instructions, invokes an LLM, and produces structured outputs.

The application also incorporates input security, error handling, output validation, and automated quality evaluation to improve reliability and maintainability.

## Key Features

- **Multi-domain automation:** Supports e-commerce, medical, and quantum computing-related tasks.
- **Structured prompt engineering:** Uses domain-specific prompt templates to guide LLM responses.
- **Input validation:** Checks user input and verifies task relevance before processing.
- **Security validation:** Applies Unicode normalization, input-length restrictions, and prompt-injection pattern checks.
- **Structured output generation:** Uses Pydantic schemas to validate generated responses.
- **LLM reliability:** Includes error handling for API configuration, invalid inputs, and execution failures.
- **Quality evaluation:** Evaluates generated responses using task-specific quality criteria.
- **Automated testing:** Includes unit, integration, validation, security, and performance tests.
- **Report generation:** Saves generated task outputs and evaluation results for inspection.

## Supported Tasks

### 1. E-commerce Automation

**Criticality:** Medium

Processes e-commerce-related queries using structured prompts and domain-specific validation.

### 2. Medical Domain Automation

**Criticality:** High

Handles medical-domain queries using structured response requirements and validated output schemas.

The system is intended for demonstration and evaluation purposes, not as a substitute for professional medical advice.

### 3. Quantum Computing vs. Classical AI

**Criticality:** Low / Medium / High

Generates a structured technical comparison of classical AI and quantum computing, covering practical feasibility, hardware limitations, scalability, and potential applications across different criticality levels.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| LLM Framework | LangChain |
| LLM Provider | Google Gemini |
| Data Validation | Pydantic |
| Testing Framework | Pytest |
| Configuration Management | Python dotenv |
| Prompt Management | LangChain ChatPromptTemplate |

## System Architecture

The application follows a modular architecture that separates task execution, prompt construction, validation, security, and evaluation.

**Processing workflow:**

1. User selects a task through the command-line interface.
2. The input is checked by security and validation components.
3. Task-specific prompt instructions are constructed.
4. The configured LLM processes the request.
5. Generated responses are validated against their respective output schemas.
6. Errors are handled through dedicated exception classes.
7. Outputs and evaluation reports are generated.

## Project Structure

```text
prompt-automation-challenge/
│
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
│
├── src/
│   ├── chains/
│   ├── prompts/
│   ├── evaluation/
│   ├── security.py
│   ├── validators.py
│   ├── schemas.py
│   └── exceptions.py
│
├── tests/
│
├── reports/
│
└── outputs/
    └── outputscreenshots/
```

## Installation and Setup

### Prerequisites

- Python 3.12 or later
- Google Gemini API key
- Git

### 1. Create a virtual environment

```bash
python -m venv pe
```

### 2. Activate the environment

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

### 4. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a reference.

Add your Google Gemini API key and configure the model settings as specified in the example file.

Keep API keys private. Never commit the `.env` file.

## Running the Application

Start the application using:

```bash
python main.py
```

The command-line interface provides three task options:

```text
=== PROMPT AUTOMATION CHALLENGE ===

1. E-commerce Automation (Medium Criticality)
2. Medical Domain Automation (High Criticality)
3. Quantum Computing vs AI (Low / Medium / High Criticality)

Select a task (1, 2, or 3):
```

Select a task and enter the relevant query. The application processes the request and generates the corresponding output.

## Testing

The project uses Pytest for automated testing.

Run the complete test suite:

```bash
python -m pytest -v
```

Run an individual test module:

```bash
python -m pytest tests/test_security.py -v
```

### Test Results

**Latest recorded test execution:**

- 111 tests passed
- 1 test skipped
- 0 test failures

The skipped test is the optional live Gemini integration test, which requires explicit API-test configuration.

To run the live integration test:

```bash
RUN_LIVE_GEMINI_TESTS=1 python -m pytest tests/test_llm.py -v
```

The test suite covers:

- Task-specific prompt chains
- Input and task validation
- Security checks
- Structured output schemas
- LLM integration and error handling
- Main application execution
- Quality evaluation
- Performance-related checks

## Generated Outputs

The application maintains separate directories for generated results and evaluation reports.

- `outputs/` contains generated task outputs and test execution screenshots.
- `reports/` contains task-specific Markdown and JSON reports.
- Evaluation results provide an additional way to inspect response quality.

## Design Considerations

The implementation focuses on:

- **Modularity:** Independent components make the application easier to maintain and extend.
- **Reliability:** Input checks, structured schemas, and exception handling help prevent invalid processing.
- **Security:** Input normalization and prompt-injection checks add an additional validation layer.
- **Consistency:** Domain-specific prompt templates and output schemas encourage predictable responses.
- **Testability:** Automated tests verify individual components as well as application workflows.

## Future Improvements

- Expand support for additional task domains.
- Introduce more comprehensive evaluation metrics.
- Improve monitoring of LLM response quality.
- Explore support for additional LLM providers.
- Extend automated testing with more edge cases.


GitHub: [@lekhyasriv](https://github.com/lekhyasriv)

LinkedIn: [V. Lekhyasri](https://www.linkedin.com/in/lekhya-sri-vishwanatha-05bba8403/)
