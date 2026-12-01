# Prompt Automation Challenge

An AI-powered prompt automation system developed using Python, LangChain, Google Gemini, and Pydantic. The application processes domain-specific queries, validates user inputs, generates structured AI-driven analysis, and exports reports in multiple formats.

## Overview

The system consists of three independent automation pipelines designed for different domains and criticality levels.

1. **E-commerce Automation** – Medium Criticality
2. **Medical Domain Automation** – High Criticality
3. **Quantum Computing vs Classical AI** – Low, Medium, and High Criticality

## Features

- Modular architecture with reusable base chains.
- Domain-specific prompt templates.
- Structured LLM responses using Pydantic schemas.
- Input sanitization and normalization.
- Prompt-injection detection.
- Task-specific question relevance validation.
- Google Gemini integration through LangChain.
- Error handling and LLM execution management.
- Markdown, JSON, and TXT report generation.
- Automated unit, integration, security, and performance tests.
- GitHub Actions continuous integration.

## Technology Stack

- Python
- LangChain
- Google Gemini
- Pydantic
- Pytest
- GitHub Actions

## Project Structure

```text
promptengineernig/
│
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
│
├── src/
│   ├── chains/
│   │   ├── base.py
│   │   ├── ecommerce.py
│   │   ├── medical.py
│   │   └── quantum.py
│   │
│   ├── prompts/
│   │   ├── task1_prompt.py
│   │   ├── task2_prompt.py
│   │   └── task3_prompt.py
│   │
│   ├── utils/
│   │   ├── exporter.py
│   │   └── txt_exporter.py
│   │
│   ├── exceptions.py
│   ├── llm.py
│   ├── schemas.py
│   ├── security.py
│   └── validators.py
│
├── tests/
│   ├── conftest.py
│   ├── test_integration.py
│   ├── test_performance.py
│   ├── test_schemas.py
│   ├── test_security.py
│   ├── test_task1.py
│   ├── test_task2.py
│   ├── test_task3.py
│   ├── test_validators.py
│   └── test_chain_validation.py
│
├── reports/
└── outputs/
```

## Installation and Setup

### Prerequisites

- Python 3
- pip
- Google Gemini API key

### 1. Create a Virtual Environment

```bash
python -m venv pe
```

Activate the environment.

macOS/Linux:

```bash
source pe/bin/activate
```

Windows:

```bash
pe\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file in the project root and add your Gemini API key:

```env
GOOGLE_API_KEY=your_api_key_here
```

## Running the Application

Start the application using:

```bash
python main.py
```

Select one of the three available tasks and enter a question relevant to the selected domain.

The application processes the query through the corresponding automation pipeline and generates structured reports.

## Running Tests

Execute the complete test suite:

```bash
python -m pytest -q
```

To run the live Gemini integration test:

```bash
RUN_LIVE_GEMINI_TESTS=1 python -m pytest tests/test_integration.py -v
```

The live integration test requires a valid Gemini API key.

## Generated Reports

The application generates reports in the following directories:

- `reports/` – Markdown and JSON reports.
- `outputs/` – Plain-text reports.

Each task generates its own reports containing the corresponding AI analysis.

## Continuous Integration

GitHub Actions automatically runs the test suite on pushes and pull requests targeting the `main` branch.

## Future Enhancements

- Semantic question relevance classification.
- Additional domain-specific automation pipelines.
- Advanced response quality evaluation.
- Improved LLM performance monitoring.
- Extended testing and validation capabilities.
