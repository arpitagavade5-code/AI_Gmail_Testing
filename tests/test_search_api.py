
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
TOKEN_FILE = PROJECT_DIR / "auth" / "token.json"

SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly",
    "https://www.googleapis.com/auth/gmail.send",
    "https://www.googleapis.com/auth/gmail.modify"
]


def safe_print(text):
    safe_text = text.encode("ascii", "backslashreplace").decode("ascii")
    print(safe_text)


def test_search_emails():
    creds = Credentials.from_authorized_user_file(
        str(TOKEN_FILE), SCOPES
    )

    service = build("gmail", "v1", credentials=creds)

    results = service.users().messages().list(
        userId="me",
        q="Google",
        maxResults=10
    ).execute()

    messages = results.get("messages", [])

    print(f"\nSearch results found: {len(messages)}")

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

        safe_print(f"From: {sender} | Subject: {subject}")

    assert len(messages) > 0, "No emails found for search: Google"
