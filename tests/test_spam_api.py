
import os
from pathlib import Path

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build


TOKEN_FILE = Path(__file__).parent.parent / "auth" / "token.json"

SCOPES = [
    "https://www.googleapis.com/auth/gmail.modify",
]


def test_mark_email_spam_and_not_spam():

    # Get test recipient
    recipient = os.getenv("GMAIL_TEST_RECIPIENT")

    if not recipient:
        recipient = input(
            "Enter your dedicated test Gmail address: "
        ).strip()

    assert recipient, "Recipient email address is required"

    # Authenticate with Gmail API
    creds = Credentials.from_authorized_user_file(
        str(TOKEN_FILE),
        SCOPES
    )

    service = build("gmail", "v1", credentials=creds)

    # Find a test email
    query = f"to:{recipient}"

    results = service.users().messages().list(
        userId="me",
        q=query,
        maxResults=10
    ).execute()

    messages = results.get("messages", [])

    assert messages, f"No email found for recipient: {recipient}"

    message_id = messages[0]["id"]

    print("\nEmail found:", message_id)

    # Retrieve email
    message = service.users().messages().get(
        userId="me",
        id=message_id,
        format="full"
    ).execute()

    label_ids = message.get("labelIds", [])

    # Mark email as Spam
    if "SPAM" not in label_ids:

        service.users().messages().modify(
            userId="me",
            id=message_id,
            body={"addLabelIds": ["SPAM"]}
        ).execute()

    # Verify email is in Spam
    spam_message = service.users().messages().get(
        userId="me",
        id=message_id,
        format="full"
    ).execute()

    spam_labels = spam_message.get("labelIds", [])

    assert "SPAM" in spam_labels, (
        "Email was not moved to Spam"
    )

    print("Email marked as Spam successfully!")

    # Remove email from Spam (Not Spam)
    service.users().messages().modify(
        userId="me",
        id=message_id,
        body={"removeLabelIds": ["SPAM"]}
    ).execute()

    # Verify email is no longer in Spam
    restored_message = service.users().messages().get(
        userId="me",
        id=message_id,
        format="full"
    ).execute()

    restored_labels = restored_message.get("labelIds", [])

    assert "SPAM" not in restored_labels, (
        "Email is still marked as Spam"
    )

    print("Email removed from Spam successfully!")
