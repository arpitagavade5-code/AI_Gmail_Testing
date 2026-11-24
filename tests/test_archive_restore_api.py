
from pathlib import Path

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

TOKEN_FILE = Path(__file__).parent.parent / "auth" / "token.json"

SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly",
    "https://www.googleapis.com/auth/gmail.send",
    "https://www.googleapis.com/auth/gmail.modify"
]


def test_archive_and_restore_email():
    creds = Credentials.from_authorized_user_file(
        str(TOKEN_FILE), SCOPES
    )

    service = build("gmail", "v1", credentials=creds)

    results = service.users().messages().list(
        userId="me",
        q="in:inbox subject:QA Automation Test Email",
        maxResults=1
    ).execute()

    messages = results.get("messages", [])

    assert messages, "Test email not found in Inbox"

    message_id = messages[0]["id"]

    print("\nTest email found in Inbox.")

    # Archive the email
    service.users().messages().modify(
        userId="me",
        id=message_id,
        body={"removeLabelIds": ["INBOX"]}
    ).execute()

    print("Email archived.")

    archived_message = service.users().messages().get(
        userId="me",
        id=message_id,
        format="minimal"
    ).execute()

    assert "INBOX" not in archived_message.get("labelIds", [])
    print("Archive verification passed.")

    # Restore the email
    service.users().messages().modify(
        userId="me",
        id=message_id,
        body={"addLabelIds": ["INBOX"]}
    ).execute()

    restored_message = service.users().messages().get(
        userId="me",
        id=message_id,
        format="minimal"
    ).execute()

    assert "INBOX" in restored_message.get("labelIds", [])
    print("Email restored successfully.")
