
from pathlib import Path

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

TOKEN_FILE = Path(__file__).parent.parent / "auth" / "token.json"
SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]


def test_read_gmail_inbox():
    creds = Credentials.from_authorized_user_file(
        str(TOKEN_FILE), SCOPES
    )

    service = build("gmail", "v1", credentials=creds)

    results = service.users().messages().list(
        userId="me", maxResults=5
    ).execute()

    messages = results.get("messages", [])

    print(f"\nMessages found: {len(messages)}")

    for message in messages:
        details = service.users().messages().get(
            userId="me",
            id=message["id"],
            format="metadata",
            metadataHeaders=["Subject", "From"]
        ).execute()

        headers = details.get("payload", {}).get("headers", [])

        subject = next(
            (h["value"] for h in headers if h["name"] == "Subject"),
            "(No subject)"
        )

        sender = next(
            (h["value"] for h in headers if h["name"] == "From"),
            "(Unknown sender)"
        )

        print(f"From: {sender} | Subject: {subject}")

    assert messages is not None
