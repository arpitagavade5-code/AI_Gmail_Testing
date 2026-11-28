# AI Agent-Based Testing of Gmail Application

## Project Overview

This project demonstrates AI agent-based software testing of Gmail using Python, Pytest, Gmail API, and AI-assisted test selection.

The system accepts testing tasks written in natural language, identifies relevant test cases, executes the selected tests, verifies results, and generates test execution reports.

The project combines API automation, simulated UI testing, and AI-assisted testing workflows to demonstrate practical QA automation concepts.

## Project Objectives

- Automate Gmail functionality using Python and Gmail API.
- Implement AI-assisted testing agents.
- Understand testing tasks written in natural language.
- Select relevant automated test cases.
- Execute test cases using Pytest.
- Validate results using assertions.
- Generate test execution reports.
- Explore AI-assisted software testing.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Automation programming language |
| Pytest | Test framework and execution |
| Gmail API | Gmail functionality automation |
| Google OAuth 2.0 | Authentication |
| Playwright | Browser automation framework |
| Gemini AI | AI-assisted test selection and analysis |
| pytest-html | HTML test reporting |
| Git & GitHub | Version control |
| VS Code | Development environment |

## AI Testing Agents

The project includes five specialized agents:

### 1. Requirement Understanding Agent
Analyzes testing requirements and identifies relevant testing scenarios.

### 2. Test Execution Agent
Selects relevant test files based on user instructions and executes tests using Pytest.

### 3. Exploratory Testing Agent
Generates exploratory testing ideas, charters, and areas requiring investigation.

### 4. Defect Identification Agent
Identifies potential defect scenarios and generates sample defect reports.

### 5. Test Summary Agent
Analyzes test execution results and generates a structured test summary report.

## Gmail Features Tested

- Inbox and email search
- Send email
- Reply and Reply All
- Forward emails
- CC and BCC
- Attachments
- Archive and restore
- Trash and restore
- Star and unstar emails
- Mark emails as read and unread
- Important emails
- Spam operations
- Gmail labels

## AI Agent Workflow

1. User provides a testing task in natural language.
2. The agent analyzes the request.
3. Relevant test cases are selected.
4. Selected tests are executed using Pytest.
5. Test results are collected and analyzed.
6. Test status is determined.
7. Reports are generated.

## Example Testing Tasks

- Read my inbox emails.
- Search for emails containing the word testing.
- Send a test email.
- Archive an email.
- Restore an archived email.
- Star an email.
- Move an email to trash and restore it.

## Project Structure

```text
AI_Gmail_Testing/
│
├── agent/
│   ├── requirement_agent.py
│   ├── test_agent.py
│   ├── exploratory_agent.py
│   ├── defect_agent.py
│   └── test_summary_agent.py
│
├── tests/
│
├── pages/
│
├── test_data/
│
├── auth/
│
├── reports/
│
├── requirements.txt
├── gemini_test.py
└── README.md
```

## Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/arpitagavade5-code/AI_Gmail_Testing.git
```

### 2. Open the project

Open the project folder in VS Code.

### 3. Create a virtual environment

```powershell
python -m venv .venv
```

### 4. Activate the virtual environment

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```powershell
pip install -r requirements.txt
```

### 6. Configure Gmail API authentication

Configure Google OAuth credentials for Gmail API access.

Keep credentials, tokens, and other sensitive authentication files private. Never commit them to GitHub.

### 7. Run the AI Testing Agent

```powershell
python agent/test_agent.py
```

Enter your testing task in natural language when prompted.

### 8. Run the test suite

```powershell
python -m pytest -v
```

### 9. Generate the HTML test report

```powershell
python -m pytest -v -s --html=reports/final_project_report.html --self-contained-html
```

## Test Execution Results

The complete test suite was executed successfully.

| Metric | Result |
|---|---:|
| Total Tests | 30 |
| Passed | 30 |
| Failed | 0 |
| Skipped | 0 |
| Execution Time | 117.64 seconds |
| Warnings | 1 |

**Test Status: 30 Passed, 0 Failed**

## Project Limitations

- Gmail API automation was used for Gmail functionality testing.
- Google restricted automated browser login during the project.
- UI testing is simulated and does not represent a complete live browser-based Gmail UI test suite.
- Exploratory testing and defect identification agents generate testing ideas and sample reports rather than confirming live Gmail defects.
- Some AI-assisted report generation may use local fallback logic when AI services are unavailable.

## Future Enhancements

- Implement real browser-based Gmail UI testing.
- Expand AI-based test case generation.
- Improve exploratory testing automation.
- Integrate CI/CD pipelines.
- Improve test coverage and reporting.
- Add more intelligent defect analysis.

## Author

QA Automation Project – AI Agent-Based Testing of Gmail Application
