
from pathlib import Path
from email.mime.text import MIMEText
import base64
import os

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

TOKEN_FILE = Path(__file__).parent.parent / "auth" / "token.json"

SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly",
    "https://www.googleapis.com/auth/gmail.send"
]


def test_send_email():
    recipient = os.getenv("GMAIL_TEST_RECIPIENT")

    if not recipient:
        recipient = input("Enter your dedicated test Gmail address: ").strip()

    assert recipient, "Recipient email address is required"

    creds = Credentials.from_authorized_user_file(
        str(TOKEN_FILE), SCOPES
    )

    service = build("gmail", "v1", credentials=creds)

    message = MIMEText(
        "This email was sent automatically by our Gmail QA testing project."
    )

    message["to"] = recipient
    message["subject"] = "QA Automation Test Email"

    encoded_message = base64.urlsafe_b64encode(
        message.as_bytes()
    ).decode()

    body = {"raw": encoded_message}

    sent_message = service.users().messages().send(
        userId="me", body=body
    ).execute()

    message_id = sent_message["id"]
    assert message_id, "Message ID was not returned"

    print("\nEmail sent successfully!")
    print("Message ID:", message_id)

    # Verify the sent message
    retrieved_message = service.users().messages().get(
        userId="me",
        id=message_id,
        format="full"
    ).execute()

    # Verify SENT label
    labels = retrieved_message.get("labelIds", [])
    assert "SENT" in labels, "Email was not found in Sent status"

    # Verify recipient and subject
    headers = retrieved_message["payload"]["headers"]

    header_dict = {
        header["name"].lower(): header["value"]
        for header in headers
    }

    assert recipient.lower() in header_dict.get("to", "").lower()
    assert header_dict.get("subject") == "QA Automation Test Email"

    print("Sent label verified.")
    print("Recipient verified.")
    print("Subject verified.")
    print("Send email test passed.")
