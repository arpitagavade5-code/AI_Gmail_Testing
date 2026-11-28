
import subprocess
from pathlib import Path
from datetime import datetime
import re
import os
import json
from dotenv import load_dotenv
from google import genai

PROJECT_DIR = Path(__file__).resolve().parent.parent
REPORT_DIR = PROJECT_DIR / "reports"
PYTHON = str(PROJECT_DIR / ".venv" / "Scripts" / "python.exe")

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found in .env file")

client = genai.Client(api_key=api_key)

TEST_MAP = {
    "star": "tests/test_star_email_api.py",
    "trash": "tests/test_trash_restore_api.py",
    "archive": "tests/test_archive_restore_api.py",
    "label": "tests/test_create_label_api.py",
    "reply": "tests/test_reply_email_api.py",
    "reply_all": "tests/test_reply_all_api.py",
    "forward": "tests/test_forward_email_api.py",
    "send": "tests/test_send_email_api.py",
    "search": "tests/test_search_api.py",
    "read": "tests/test_read_unread_api.py",
    "cc_bcc": "tests/test_cc_bcc_api.py",
    "inbox": "tests/test_inbox_api.py",
    "attachment": "tests/test_attachment_api.py",
    "important": "tests/test_important_api.py",
    "spam": "tests/test_spam_api.py",
    "remove_label": "tests/test_remove_label_api.py",
}


def understand_task(task):

    available_tests = {
        "star": "Star or unstar emails",
        "trash": "Move emails to trash and restore them",
        "archive": "Archive emails and restore them to inbox",
        "label": "Create Gmail labels",
        "reply": "Reply to emails",
        "reply_all": "Reply to all email participants",
        "forward": "Forward emails to a recipient",
        "send": "Send emails",
        "search": "Search emails",
        "read": "Mark emails read or unread",
        "cc_bcc": "Send emails using CC and BCC recipients",
        "inbox": "Read and list inbox emails",
        "attachment": "Send emails with attachments and download and validate attachments",
        "important": "Mark emails important and remove the important marker",
        "spam": "Mark emails as spam and remove them from spam",
        "remove_label": "Apply a Gmail label, verify it, remove it and verify removal",
    }

    prompt = f"""
    You are an intelligent QA Test Selection Agent.

    Understand the user's testing task and select the relevant
    automated test categories from the approved list below.

    Approved test categories and their descriptions:
    {json.dumps(available_tests, indent=2)}

    User testing task:
    {task}

    Rules:
    - Select only categories from the approved list.
    - Select all categories that are genuinely relevant.
    - Do not invent test categories.
    - Return ONLY a JSON array of category keys.
    - Example: ["send", "cc_bcc"]
    - If no category matches, return [].
    """

    response = client.interactions.create(
        model="gemini-3.6-flash",
        input=prompt
    )

    ai_output = response.output_text.strip()
    ai_output = re.sub(r"```json|```", "", ai_output).strip()

    selected_categories = json.loads(ai_output)

    if not isinstance(selected_categories, list):
        raise ValueError("AI returned an invalid selection format.")

    selected_categories = [
        category for category in selected_categories
        if category in TEST_MAP
    ]

    selected_tests = list(dict.fromkeys(
        TEST_MAP[category] for category in selected_categories
    ))

    return selected_tests


def run_agent():

    REPORT_DIR.mkdir(exist_ok=True)

    print("===== AI Gmail Testing Agent =====")

    task = input("\nDescribe the testing task: ")

    print("\nGemini AI is understanding your task...")

    try:
        selected_tests = understand_task(task)

    except Exception as error:
        print("\nAI test selection failed:", error)
        return

    if not selected_tests:
        print("\nAgent could not identify a matching test.")
        return

    print("\nAI Agent selected the following tests:")

    for test in selected_tests:
        print("-", test)

    recipient = input(
        "\nEnter your dedicated test Gmail address: "
    ).strip()

    if not recipient:
        print("\nRecipient email address is required.")
        return

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    report_file = REPORT_DIR / f"agent_report_{timestamp}.html"

    start_time = datetime.now()

    command = [
        PYTHON,
        "-m",
        "pytest",
        *selected_tests,
        "-v",
        "-s",
        f"--html={report_file}",
        "--self-contained-html",
    ]

    process_env = os.environ.copy()
    process_env["GMAIL_TEST_RECIPIENT"] = recipient

    print("\n===== Executing Selected Tests =====")

    result = subprocess.Popen(
        command,
        cwd=PROJECT_DIR,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        encoding="utf-8",
        errors="replace",
        bufsize=1,
        env=process_env,
    )

    output_lines = []

    for line in result.stdout:
        print(line, end="", flush=True)
        output_lines.append(line)

    result.wait()

    output = "".join(output_lines)

    end_time = datetime.now()
    execution_time = (end_time - start_time).total_seconds()

    passed = re.search(r"(\d+) passed", output)
    failed = re.search(r"(\d+) failed", output)
    skipped = re.search(r"(\d+) skipped", output)

    passed_tests = int(passed.group(1)) if passed else 0
    failed_tests = int(failed.group(1)) if failed else 0
    skipped_tests = int(skipped.group(1)) if skipped else 0

    total_tests = passed_tests + failed_tests + skipped_tests

    overall_status = (
        "PASSED" if result.returncode == 0 else "FAILED"
    )

    print("\n===== AI AGENT FINAL REPORT =====")

    print("User Task:", task)
    print("Selected test files:", len(selected_tests))
    print("Total tests executed:", total_tests)
    print("Passed:", passed_tests)
    print("Failed:", failed_tests)
    print("Skipped:", skipped_tests)
    print("Overall Status:", overall_status)
    print(f"Execution Time: {execution_time:.2f} seconds")
    print("HTML Report saved:", report_file)

    print("\n===== AGENT EXECUTION COMPLETED =====")


if __name__ == "__main__":
    run_agent()
