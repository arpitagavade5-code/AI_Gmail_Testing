import subprocess
from pathlib import Path
from datetime import datetime
import re

PROJECT_DIR = Path(__file__).resolve().parent.parent
REPORT_DIR = PROJECT_DIR / "reports"
PYTHON = str(PROJECT_DIR / ".venv" / "Scripts" / "python.exe")

TEST_MAP = {
    "star": "tests/test_star_email_api.py",
    "trash": "tests/test_trash_restore_api.py",
    "archive": "tests/test_archive_restore_api.py",
    "label": "tests/test_create_label_api.py",
    "reply": "tests/test_reply_email_api.py",
    "send": "tests/test_send_email_api.py",
    "search": "tests/test_search_api.py",
    "read": "tests/test_read_unread_api.py",
    "cc bcc": "tests/test_cc_bcc_api.py",
    "inbox": "tests/test_inbox_api.py",
}

KEYWORDS = {
    "star": ["star", "favorite", "favourite"],
    "trash": ["trash", "delete", "deleted"],
    "archive": ["archive", "archived"],
    "label": ["label", "labels", "categorize"],
    "reply": ["reply", "respond"],
    "send": ["send", "sending", "compose"],
    "search": ["search", "find", "look for"],
    "read": ["read", "unread"],
    "cc bcc": ["cc", "bcc", "carbon copy", "blind copy"],
    "inbox": ["inbox", "list emails", "view emails"],
}

ARCHIVE_INTENT_PHRASES = [
    "remove from inbox",
    "remove an email from my inbox",
    "remove email from inbox",
    "take it out of the inbox",
    "take email out of inbox",
    "keep the email but remove it from inbox",
    "without deleting it",
    "without delete",
    "archive email",
    "archive message",
]


def understand_task(task):
    task = task.lower()
    selected_tests = []

    archive_intent = any(
        phrase in task for phrase in ARCHIVE_INTENT_PHRASES
    )

    if archive_intent:
        selected_tests.append(TEST_MAP["archive"])

    for category, words in KEYWORDS.items():

        # Avoid selecting inbox-reading test for archive intent
        if category == "inbox" and archive_intent:
            continue

        # Archive test already selected
        if category == "archive" and archive_intent:
            continue

        for word in words:
            pattern = r"\b" + re.escape(word) + r"\b"

            if re.search(pattern, task):
                selected_tests.append(TEST_MAP[category])
                break

    return selected_tests


def run_agent():
    REPORT_DIR.mkdir(exist_ok=True)

    print("===== AI Gmail Testing Agent =====")
    task = input("\nDescribe the testing task: ")

    print("\nAI is understanding your task...")
    selected_tests = understand_task(task)

    if not selected_tests:
        print("\nAgent could not identify a matching test.")
        return

    print("\nAgent selected the following tests:")

    for test in selected_tests:
        print("-", test)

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

    print("\n===== Executing Selected Tests =====")

    result = subprocess.run(
        command,
        cwd=PROJECT_DIR,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )

    print(result.stdout)

    if result.stderr:
        print(result.stderr)

    end_time = datetime.now()
    execution_time = (end_time - start_time).total_seconds()

    output = result.stdout + result.stderr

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