
from pathlib import Path

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

TOKEN_FILE = Path(__file__).parent.parent / "auth" / "token.json"

SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly",
    "https://www.googleapis.com/auth/gmail.send",
    "https://www.googleapis.com/auth/gmail.modify"
]


def test_mark_unread_and_read():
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

    assert messages, "QA test email not found"

    message_id = messages[0]["id"]

    # Mark as unread
    service.users().messages().modify(
        userId="me",
        id=message_id,
        body={"addLabelIds": ["UNREAD"]}
    ).execute()

    unread_message = service.users().messages().get(
        userId="me",
        id=message_id,
        format="minimal"
    ).execute()

    assert "UNREAD" in unread_message.get("labelIds", [])
    print("\nEmail successfully marked as unread.")

    # Mark as read
    service.users().messages().modify(
        userId="me",
        id=message_id,
        body={"removeLabelIds": ["UNREAD"]}
    ).execute()

    read_message = service.users().messages().get(
        userId="me",
        id=message_id,
        format="minimal"
    ).execute()

    assert "UNREAD" not in read_message.get("labelIds", [])
    print("Email successfully marked as read.")
