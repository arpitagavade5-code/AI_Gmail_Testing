# AI Agent-Based Testing of Gmail Application

## Project Overview

This project is an AI Agent-Based Testing system designed to automate testing of Gmail functionalities using Python, Pytest, Gmail API, and Playwright.

The testing agent accepts a task in natural language, identifies the relevant automated test cases, executes them, and generates an HTML test report.
## Project Objectives

- Automate Gmail functionalities using Python and Gmail API.
- Build an agent that understands user tasks written in natural language.
- Automatically select relevant test cases based on user requests.
- Execute selected test cases using Pytest.
- Verify Gmail operations through automated assertions.
- Generate HTML test reports.
- Practice real-world QA automation and AI Agent testing concepts.
## Technologies Used

- **Python** – Programming language used for automation.
- **Pytest** – Test execution and test framework.
- **Playwright** – Browser automation.
- **Gmail API** – Interacting with Gmail functionalities.
- **Google OAuth 2.0** – Authentication and authorization.
- **HTML** – Demo application and test report presentation.
- **pytest-html** – HTML test report generation.
- **VS Code** – Development environment.
## Automated Gmail Features

The project automates and verifies the following Gmail operations:

- Read inbox emails.
- Search emails.
- Send emails.
- Reply to emails.
- Send emails using CC and BCC.
- Archive emails and restore them.
- Create Gmail labels and apply them.
- Retrieve Gmail labels.
- Mark emails as read and unread.
- Star and unstar emails.
- Move emails to trash and restore them.
- Open Gmail using browser automation.
## AI Agent Workflow

The testing agent follows these steps:

1. Accepts a testing task written in natural language.
2. Analyzes the task using predefined rules and keywords.
3. Selects the relevant automated test files.
4. Executes the selected tests using Pytest.
5. Captures test execution results.
6. Determines the test status (Passed or Failed).
7. Generates an HTML test report.

### Example Agent Tasks

- "Read my inbox emails."
- "Search for emails containing the word testing."
- "Send a test email."
- "Archive an email without deleting it."
- "Move an email to trash and then restore it."
- "Star an email and verify it."
## Installation and Execution

### 1. Clone or download the project
Download the project to your local machine.

### 2. Open the project
Open the project folder in VS Code.

### 3. Activate the virtual environment

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```powershell
pip install -r requirements.txt
```

### 5. Run the AI Testing Agent

```powershell
python agent/test_agent.py
```

Enter your testing task in natural language when prompted.

### 6. Run the complete test suite

```powershell
pytest -v
```

### 7. Generate the HTML test report

The agent generates an HTML report automatically after executing the selected tests.
## Test Execution Results

The complete test suite was executed successfully.

- **Total Tests:** 24
- **Passed:** 24
- **Failed:** 0
- **Execution Time:** 51.36 seconds

All 24 tests passed successfully during the complete test execution.

### Test Execution Command

```powershell
pytest -v
```

### Test Result

24 passed, 1 warning.