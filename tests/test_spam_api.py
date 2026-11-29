import os
from pathlib import Path

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build


TOKEN_FILE = Path(__file__).parent.parent / "auth" / "token.json"

SCOPES = [
    "https://www.googleapis.com/auth/gmail.modify",
]


def test_mark_email_spam_and_not_spam():

    recipient = os.getenv("GMAIL_TEST_RECIPIENT")

    if not recipient:
        recipient = input(
            "Enter your dedicated test Gmail address: "
        ).strip()

    assert recipient, "Recipient email address is required"

    creds = Credentials.from_authorized_user_file(
        str(TOKEN_FILE), SCOPES
    )

    service = build("gmail", "v1", credentials=creds)

    # Search only for our project test email
    query = f"to:{recipient} subject:'QA Automation Test Email'"

    results = service.users().messages().list(
        userId="me",
        q=query,
        maxResults=10
    ).execute()

    messages = results.get("messages", [])

    assert messages, "No matching QA test email found"

    message_id = messages[0]["id"]

    message = service.users().messages().get(
        userId="me",
        id=message_id,
        format="full"
    ).execute()

    label_ids = message.get("labelIds", [])

    # Mark as Spam
    if "SPAM" not in label_ids:
        service.users().messages().modify(
            userId="me",
            id=message_id,
            body={"addLabelIds": ["SPAM"]}
        ).execute()

    spam_message = service.users().messages().get(
        userId="me",
        id=message_id,
        format="full"
    ).execute()

    assert "SPAM" in spam_message.get("labelIds", [])

    print("QA test email marked as Spam.")

    # Restore email (Not Spam)
    service.users().messages().modify(
        userId="me",
        id=message_id,
        body={"removeLabelIds": ["SPAM"]}
    ).execute()

    restored_message = service.users().messages().get(
        userId="me",
        id=message_id,
        format="full"
    ).execute()

    assert "SPAM" not in restored_message.get("labelIds", [])

    print("QA test email removed from Spam.")