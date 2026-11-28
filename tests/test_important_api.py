
import os
from pathlib import Path

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build


TOKEN_FILE = Path(__file__).parent.parent / "auth" / "token.json"

SCOPES = [
    "https://www.googleapis.com/auth/gmail.modify",
]


def test_mark_email_important_and_unimportant():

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

    # Search for an email sent to the test recipient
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

    # Retrieve email labels
    message = service.users().messages().get(
        userId="me",
        id=message_id,
        format="full"
    ).execute()

    label_ids = message.get("labelIds", [])

    # Mark email as Important
    if "IMPORTANT" not in label_ids:

        service.users().messages().modify(
            userId="me",
            id=message_id,
            body={"addLabelIds": ["IMPORTANT"]}
        ).execute()

    # Verify Important marker
    updated_message = service.users().messages().get(
        userId="me",
        id=message_id,
        format="full"
    ).execute()

    updated_labels = updated_message.get("labelIds", [])

    assert "IMPORTANT" in updated_labels, (
        "Email was not marked as Important"
    )

    print("Email marked as Important successfully!")

    # Remove Important marker
    service.users().messages().modify(
        userId="me",
        id=message_id,
        body={"removeLabelIds": ["IMPORTANT"]}
    ).execute()

    # Verify Important marker removed
    final_message = service.users().messages().get(
        userId="me",
        id=message_id,
        format="full"
    ).execute()

    final_labels = final_message.get("labelIds", [])

    assert "IMPORTANT" not in final_labels, (
        "Important marker was not removed"
    )

    print("Important marker removed successfully!")
