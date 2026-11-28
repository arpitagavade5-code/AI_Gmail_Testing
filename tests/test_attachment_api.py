
from pathlib import Path
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication
import base64
import os

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build


TOKEN_FILE = Path(__file__).parent.parent / "auth" / "token.json"

SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly",
    "https://www.googleapis.com/auth/gmail.send"
]


def decode_attachment(data):
    """Decode Gmail's URL-safe Base64 attachment data."""
    data += "=" * (-len(data) % 4)
    return base64.urlsafe_b64decode(data)


def get_all_parts(payload):
    """Find all MIME parts, including nested attachment parts."""
    parts = []

    for part in payload.get("parts", []):
        parts.append(part)
        parts.extend(get_all_parts(part))

    return parts


def test_send_email_with_attachment(tmp_path):

    recipient = os.getenv("GMAIL_TEST_RECIPIENT")

    if not recipient:
        recipient = input(
            "Enter your dedicated test Gmail address: "
        ).strip()

    assert recipient, "Recipient email address is required"

    # Create a sample attachment
    attachment_content = b"This is a sample Gmail QA attachment."
    attachment_file = tmp_path / "qa_test_attachment.txt"
    attachment_file.write_bytes(attachment_content)

    # Authenticate with Gmail API
    creds = Credentials.from_authorized_user_file(
        str(TOKEN_FILE), SCOPES
    )

    service = build("gmail", "v1", credentials=creds)

    # Create email with attachment
    message = MIMEMultipart()
    message["to"] = recipient
    message["subject"] = "QA Attachment Automation Test"

    message.attach(
        MIMEText(
            "This email contains an automated QA test attachment."
        )
    )

    attachment = MIMEApplication(
        attachment_content,
        _subtype="octet-stream"
    )

    attachment.add_header(
        "Content-Disposition",
        "attachment",
        filename=attachment_file.name
    )

    message.attach(attachment)

    encoded_message = base64.urlsafe_b64encode(
        message.as_bytes()
    ).decode()

    body = {"raw": encoded_message}

    # Send email
    sent_message = service.users().messages().send(
        userId="me",
        body=body
    ).execute()

    message_id = sent_message["id"]

    print("\nEmail with attachment sent successfully!")
    print("Message ID:", message_id)

    assert message_id, "Message ID was not returned"

    # Retrieve the sent email
    retrieved_message = service.users().messages().get(
        userId="me",
        id=message_id,
        format="full"
    ).execute()

    payload = retrieved_message.get("payload", {})
    all_parts = get_all_parts(payload)

    # Find the expected attachment
    matching_parts = [
        part for part in all_parts
        if part.get("filename") == attachment_file.name
    ]

    assert matching_parts, "Attachment was not found in the sent email"

    attachment_part = matching_parts[0]
    attachment_body = attachment_part.get("body", {})

    # Download attachment data
    if attachment_body.get("data"):
        downloaded_content = decode_attachment(
            attachment_body["data"]
        )

    elif attachment_body.get("attachmentId"):
        attachment_data = service.users().messages().attachments().get(
            userId="me",
            messageId=message_id,
            id=attachment_body["attachmentId"]
        ).execute()

        downloaded_content = decode_attachment(
            attachment_data["data"]
        )

    else:
        raise AssertionError("Attachment data was not available")

    # Validate downloaded file contents
    assert downloaded_content == attachment_content, (
        "Downloaded attachment content does not match original file"
    )

    print("Attachment found:", attachment_file.name)
    print("Attachment downloaded and validated successfully!")
