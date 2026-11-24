
import os
from pathlib import Path

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly",
    "https://www.googleapis.com/auth/gmail.send",
    "https://www.googleapis.com/auth/gmail.modify"
]

BASE_DIR = Path(__file__).resolve().parent.parent
TOKEN_FILE = BASE_DIR / "auth" / "token.json"


def test_star_and_unstar_email():

    creds = Credentials.from_authorized_user_file(
        str(TOKEN_FILE), SCOPES
    )

    service = build("gmail", "v1", credentials=creds)

    results = service.users().messages().list(
        userId="me",
        q="in:inbox subject:QA Automation Test Email",
        maxResults=10
    ).execute()

    messages = results.get("messages", [])

    assert messages, "QA test email not found in Inbox"

    message_id = messages[0]["id"]

    print("\nQA test email found.")

    # Add STARRED label
    service.users().messages().modify(
        userId="me",
        id=message_id,
        body={"addLabelIds": ["STARRED"]}
    ).execute()

    message = service.users().messages().get(
        userId="me",
        id=message_id,
        format="metadata"
    ).execute()

    assert "STARRED" in message["labelIds"]

    print("Email starred successfully.")

    # Remove STARRED label
    service.users().messages().modify(
        userId="me",
        id=message_id,
        body={"removeLabelIds": ["STARRED"]}
    ).execute()

    message = service.users().messages().get(
        userId="me",
        id=message_id,
        format="metadata"
    ).execute()

    assert "STARRED" not in message["labelIds"]

    print("Star removed successfully.")
