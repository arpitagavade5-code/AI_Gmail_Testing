# TEST STRATEGY
## AI Agent-Based Testing of Gmail Application

### 1. Project Overview

The objective of this project is to evaluate important Gmail functionalities using Python, Pytest, Gmail API automation, and AI-assisted testing agents.

The project demonstrates how AI agents can support requirement analysis, test execution, exploratory testing, defect identification, and test reporting.

### 2. Testing Objectives

- Verify important Gmail email-management functionalities.
- Validate positive and negative test scenarios.
- Automate API-based functional test cases using Python and Pytest.
- Use AI agents to assist QA activities.
- Identify potential defects and document findings.
- Generate test execution and summary reports.

### 3. Scope of Testing

**In Scope**
- Gmail inbox and email retrieval
- Compose and send emails
- To, CC, and BCC validation
- Reply, Reply All, and Forward
- Email search
- Read and unread status
- Archive and restore
- Star and unstar
- Important and unimportant status
- Labels: create, apply, list, and remove
- Trash and restore
- Spam management
- Attachment sending and retrieval
- AI agent functionality

**Out of Scope / Limited Coverage**
- Complete live Gmail browser UI automation
- Full Gmail authentication and security testing
- Gmail internal infrastructure and performance testing
- Exhaustive attachment file-type and size-limit validation

### 4. Testing Approach

**API Testing**

Gmail API is used to perform functional operations and validate responses, message metadata, labels, and attachments.

**UI Automation**

A Gmail Page Object Model is maintained in `pages/gmail_page.py`. Live automated Gmail login is restricted by Google's security protections. Therefore, complete live UI execution is not claimed.

**AI-Assisted Testing**

Five agents support the testing workflow:

1. Requirement Understanding Agent
2. Test Execution Agent
3. Exploratory Testing Agent
4. Defect Identification Agent
5. Test Summary Agent

**Manual Review**

Generated test results, reports, and potential defects are reviewed to avoid treating hypothetical findings as verified Gmail defects.

### 5. Test Environment

| Component | Technology |
|---|---|
| Operating System | Windows 11 |
| Programming Language | Python 3.14 |
| Automation Framework | Pytest |
| API | Gmail API |
| Browser Automation | Selenium / UI automation prototype |
| AI Integration | Google Gemini API |
| IDE | Visual Studio Code |
| Version Control | Git and GitHub |

### 6. Test Types

- Functional Testing
- Positive Testing
- Negative Testing
- Boundary Testing
- API Testing
- Regression Testing (limited to executed test cases)
- Exploratory Testing (AI-assisted charters)
- Integration Testing
- AI Agent Testing

### 7. Entry Criteria

- Project environment is configured.
- Required Python packages are installed.
- Gmail API credentials and authorization are configured.
- Test account is available.
- Test cases and requirements are identified.

### 8. Exit Criteria

- Planned test cases have been executed or their limitations documented.
- Test results are reviewed.
- Failures and warnings are documented.
- Defect and exploratory reports are generated.
- Test summary report is prepared.

### 9. Test Data and Security

- Use a dedicated Gmail test account.
- Avoid sending test emails to unintended recipients.
- Keep OAuth credentials, access tokens, and API keys private.
- Store sensitive configuration outside source control.
- Do not commit `.env`, `credentials.json`, or `token.json` files.

### 10. Risks and Limitations

- Google may block automated browser login for security reasons.
- Gmail API quota and permission restrictions may affect execution.
- Gemini API rate limits may require a local fallback.
- Some AI-generated defect reports may be hypothetical and require manual verification.
- API tests do not replace complete end-to-end browser testing.

### 11. Deliverables

- Test Strategy
- Test Cases and Scenarios
- Python Automation Scripts
- Five AI Agent Implementations
- Exploratory Report
- Defect Report
- Test Execution Reports
- Test Summary Report
- Screenshots and Evidence (to be added where available)

### 12. Conclusion

This project demonstrates a prototype AI-assisted QA framework for testing Gmail functionalities through API automation and specialized AI agents.

The implementation provides practical experience in test design, Python automation, API validation, defect documentation, and test reporting. Complete live UI end-to-end automation remains a future enhancement.
### Defect Reporting Status

The project includes an AI Defect Identification Agent that analyzes observed failures and generates structured defect reports using Gemini AI.

Defect reports include:
- Bug title and description
- Steps to reproduce
- Expected and actual results
- Suggested severity and priority
- Environment and evidence
- Possible root cause (hypothesis)
- Recommended investigation

**Current Status:** No new confirmed Gmail application defects are claimed in this project completion review. The agent is implemented for generating reports when testing evidence of a failure is provided. AI-generated analysis and hypothetical defects are not treated as confirmed application defects.
### End-to-End Scenario Verification Status

The five required end-to-end scenarios have been documented and their implementation files reviewed.

| Scenario | Implementation reviewed | Execution status during this review |
|---|---|---|
| Compose with CC/BCC and verify Sent | `test_cc_bcc_api.py` | Not verified |
| Reply and verify conversation | `test_reply_email_api.py` | Not verified |
| Search by sender, subject, keyword and date | `test_search_api.py` | Not verified |
| Create label, apply, archive and verify | `test_create_label_api.py` | Not verified |
| Send, receive, download and validate attachment | `test_received_attachment_api.py` | Not verified |

Code review confirms that implementations exist for these scenarios. However, reviewing code does not confirm that the scenarios passed during execution.

The previously recorded pytest execution results are reported separately from this E2E scenario review.