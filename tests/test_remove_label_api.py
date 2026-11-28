
import os
from pathlib import Path

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build


TOKEN_FILE = Path(__file__).parent.parent / "auth" / "token.json"

SCOPES = [
    "https://www.googleapis.com/auth/gmail.modify",
]


def test_apply_and_remove_label():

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
    results = service.users().messages().list(
        userId="me",
        q=f"to:{recipient}",
        maxResults=10
    ).execute()

    messages = results.get("messages", [])

    assert messages, f"No email found for recipient: {recipient}"

    message_id = messages[0]["id"]

    print("\nEmail found:", message_id)

    # Create a test label
    label_name = "QA_Remove_Label_Test"

    labels_response = service.users().labels().list(
        userId="me"
    ).execute()

    labels = labels_response.get("labels", [])

    existing_label = next(
        (label for label in labels if label["name"] == label_name),
        None
    )

    if existing_label:
        label_id = existing_label["id"]
    else:
        created_label = service.users().labels().create(
            userId="me",
            body={
                "name": label_name,
                "labelListVisibility": "labelShow",
                "messageListVisibility": "show",
            }
        ).execute()

        label_id = created_label["id"]

    print("Test label:", label_name)

    # Apply label
    service.users().messages().modify(
        userId="me",
        id=message_id,
        body={"addLabelIds": [label_id]}
    ).execute()

    # Verify label is applied
    applied_message = service.users().messages().get(
        userId="me",
        id=message_id,
        format="full"
    ).execute()

    applied_labels = applied_message.get("labelIds", [])

    assert label_id in applied_labels, (
        "Label was not applied to email"
    )

    print("Label applied successfully!")

    # Remove label
    service.users().messages().modify(
        userId="me",
        id=message_id,
        body={"removeLabelIds": [label_id]}
    ).execute()

    # Verify label is removed
    restored_message = service.users().messages().get(
        userId="me",
        id=message_id,
        format="full"
    ).execute()

    restored_labels = restored_message.get("labelIds", [])

    assert label_id not in restored_labels, (
        "Label was not removed from email"
    )

    print("Label removed successfully!")
