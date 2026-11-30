# Prompt Automation Challenge

A Python-based AI prompt automation system that uses Google's Gemini API and LangChain to analyze domain-specific questions and generate structured responses across different application areas.

## Overview

The Prompt Automation Challenge is designed to demonstrate how prompt engineering and Large Language Models (LLMs) can be used to automate analytical tasks across multiple domains.

The application accepts user questions, processes them using domain-specific prompts, and generates structured AI responses through the Gemini API.

It currently supports three different tasks:

- E-commerce Automation
- Medical Automation
- AI vs Quantum Computing

Each task follows its own prompt instructions and analysis requirements to generate relevant responses.

## Features

- Interactive command-line interface.
- Three domain-specific AI automation tasks.
- Integration with Google's Gemini API.
- LangChain-based LLM interaction.
- Structured prompt templates for different domains.
- Input validation and empty-input handling.
- Separate modules for each task.
- Unit testing for application functionality.
- Integration testing support.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Google Gemini API | AI-powered response generation |
| LangChain | LLM integration and interaction |
| python-dotenv | Environment variable management |
| unittest | Automated testing |

## Project Structure

```text
prompt-automation/
│
├── main.py
│
├── tasks/
│   ├── task1_ecommerce.py
│   ├── task2_medical.py
│   └── task3_quantum.py
│
├── utils/
│   └── llm.py
│
├── tests/
│   ├── test_main.py
│   ├── test_task1.py
│   ├── test_task2.py
│   ├── test_task3.py
│   └── run_integration.py
│
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Implemented Tasks

### 1. E-commerce Automation

Analyzes the application of AI automation in e-commerce operations.

The task evaluates areas such as:

- Product recommendations.
- Inventory management.
- Order processing.
- Automation benefits and limitations.
- Potential risks and mitigation strategies.

### 2. Medical Automation

Evaluates the use of AI automation in healthcare-related applications.

The task focuses on:

- Potential applications of AI in healthcare.
- Advantages and disadvantages.
- Risks associated with automated medical decisions.
- Risk mitigation strategies.
- Importance of human supervision.

Medical automation is treated as a high-criticality application where human oversight is essential.

### 3. AI vs Quantum Computing

Explores the relationship between Artificial Intelligence and Quantum Computing.

The task focuses on comparing their capabilities, potential applications, limitations and associated risks across different criticality levels.

## Application Workflow

1. The application displays an interactive menu.
2. The user selects one of the three available tasks.
3. The user enters a domain-specific question.
4. The selected task module processes the question using its corresponding prompt instructions.
5. The prompt is sent to the Gemini model through LangChain.
6. The generated response is displayed in the terminal.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/lekhyasriv/prompt-automation.git
cd prompt-automation
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
```

### 3. Activate the environment

**macOS / Linux**

```bash
source venv/bin/activate
```

**Windows**

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Gemini API

Create a `.env` file in the root directory:

```env
GOOGLE_API_KEY=your_gemini_api_key
```

Replace the placeholder with your actual Gemini API key.

Never upload your API key or `.env` file to GitHub.

## Running the Application

Execute the following command from the project root directory:

```bash
python main.py
```

The application displays a menu where users can select an automation task and enter their questions.

## Testing

The project includes unit tests for the main application and individual task modules.

Run the unit test suite using:

```bash
python -m unittest discover -s tests -v
```

The tests cover:

- Valid task selection.
- Invalid menu selection.
- Empty question handling.
- Task-specific question processing.

An integration test script is also included:

```bash
python tests/run_integration.py
```

Integration testing can be used to evaluate the interaction between the task modules and the LLM response generation workflow.

**Note:** Tests requiring Gemini API interaction may need valid API credentials and appropriate mocking or API connectivity.

## Error Handling

The application includes input validation to handle empty questions and invalid menu selections.

Additional improvements can include more comprehensive handling of API failures, network interruptions, rate limits and unexpected model responses.

## Future Enhancements

- Develop a web-based user interface.
- Expand support for additional automation domains.
- Improve automated response validation.
- Introduce more comprehensive integration testing.
- Add structured logging and error monitoring.
- Compare outputs generated using different prompt strategies.

## Learning Outcomes

This project provides practical experience in:

- Prompt engineering and prompt design.
- Integrating Large Language Models into Python applications.
- Working with Gemini API and LangChain.
- Designing modular Python applications.
- Implementing unit and integration testing.
- Understanding domain-specific AI automation and its limitations.

## Author

**V. Lekhya sri**

GitHub: [@lekhyasriv](https://github.com/lekhyasriv)

---

*Developed as part of the Prompt Automation Challenge.*
