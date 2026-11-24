
from pathlib import Path

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

TOKEN_FILE = Path(__file__).parent.parent / "auth" / "token.json"

SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly",
    "https://www.googleapis.com/auth/gmail.send",
    "https://www.googleapis.com/auth/gmail.modify"
]


def test_trash_and_restore_email():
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

    assert messages, "QA test email not found in Inbox"

    message_id = messages[0]["id"]

    print("\nQA test email found.")

    # Move email to Trash
    service.users().messages().trash(
        userId="me",
        id=message_id
    ).execute()

    trashed_message = service.users().messages().get(
        userId="me",
        id=message_id,
        format="minimal"
    ).execute()

    assert "TRASH" in trashed_message.get("labelIds", [])
    print("Email moved to Trash successfully.")

    # Restore email from Trash
    service.users().messages().untrash(
        userId="me",
        id=message_id
    ).execute()

    restored_message = service.users().messages().get(
        userId="me",
        id=message_id,
        format="minimal"
    ).execute()

    assert "TRASH" not in restored_message.get("labelIds", [])
    print("Email restored successfully.")
