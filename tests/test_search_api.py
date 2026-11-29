
from pathlib import Path

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build


PROJECT_DIR = Path(__file__).resolve().parent.parent
TOKEN_FILE = PROJECT_DIR / "auth" / "token.json"

SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly"
]

TEST_EMAIL = "agenticai1408@gmail.com"
TEST_SUBJECT = "QA Automation Test Email"


def get_gmail_service():
    assert TOKEN_FILE.exists(), "Gmail token file not found"

    creds = Credentials.from_authorized_user_file(
        str(TOKEN_FILE), SCOPES
    )

    return build("gmail", "v1", credentials=creds)


def search_emails(service, query):
    results = service.users().messages().list(
        userId="me",
        q=query,
        maxResults=10
    ).execute()

    return results.get("messages", [])


def get_message_headers(service, message_id):
    details = service.users().messages().get(
        userId="me",
        id=message_id,
        format="metadata",
        metadataHeaders=["Subject", "From", "Date"]
    ).execute()

    headers = details.get("payload", {}).get("headers", [])

    return {
        header["name"].lower(): header["value"]
        for header in headers
    }


def safe_print(text):
    print(
        text.encode("ascii", "backslashreplace").decode("ascii")
    )


# Test 1: Search by sender
def test_search_emails_by_sender():

    service = get_gmail_service()

    query = f"from:{TEST_EMAIL}"

    messages = search_emails(service, query)

    assert messages, "No emails found for the specified sender"

    sender_found = False

    for message in messages:
        headers = get_message_headers(
            service, message["id"]
        )

        sender = headers.get("from", "")

        safe_print(f"Sender search result: {sender}")

        if TEST_EMAIL.lower() in sender.lower():
            sender_found = True

    assert sender_found, "Expected sender was not found"

    print("\nSender search test passed")


# Test 2: Search by subject
def test_search_emails_by_subject():

    service = get_gmail_service()

    query = f'subject:"{TEST_SUBJECT}"'

    messages = search_emails(service, query)

    assert messages, "No emails found for the specified subject"

    subject_found = False

    for message in messages:
        headers = get_message_headers(
            service, message["id"]
        )

        subject = headers.get("subject", "")

        safe_print(f"Subject search result: {subject}")

        if TEST_SUBJECT.lower() in subject.lower():
            subject_found = True

    assert subject_found, "Expected subject was not found"

    print("\nSubject search test passed")


# Test 3: Search by keyword
def test_search_emails_by_keyword():

    service = get_gmail_service()

    keyword = "QA Automation Test Email"

    messages = search_emails(service, keyword)

    assert messages, "No emails found for the specified keyword"

    print(f"\nKeyword: {keyword}")
    print(f"Matching emails: {len(messages)}")

    print("\nKeyword search test passed")


# Test 4: Search by date
def test_search_emails_by_date():

    service = get_gmail_service()

    # Search emails between 1 January 2000 and 31 December 2099
    query = "after:2000/01/01 before:2100/01/01"

    messages = search_emails(service, query)

    assert messages, "No emails found within the specified date range"

    print(f"\nDate search query: {query}")
    print(f"Matching emails: {len(messages)}")

    print("\nDate search test passed")
