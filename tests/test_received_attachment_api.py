import os
import base64
from pathlib import Path
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build


TOKEN_FILE = Path(__file__).parent.parent / "auth" / "token.json"

SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly",
    "https://www.googleapis.com/auth/gmail.send",
]


def decode_attachment(data):
    data += "=" * (-len(data) % 4)
    return base64.urlsafe_b64decode(data)


def get_all_parts(payload):
    parts = []

    for part in payload.get("parts", []):
        parts.append(part)
        parts.extend(get_all_parts(part))

    return parts


def test_received_email_attachment_download(tmp_path):

    recipient = os.getenv("GMAIL_TEST_RECIPIENT")

    if not recipient:
        recipient = input(
            "Enter your dedicated test Gmail address: "
        ).strip()

    assert recipient, "Recipient email address is required"

    attachment_content = b"Received email attachment QA validation."
    attachment_filename = "qa_received_attachment.txt"

    creds = Credentials.from_authorized_user_file(
        str(TOKEN_FILE), SCOPES
    )

    service = build("gmail", "v1", credentials=creds)

    # Compose a uniquely identifiable test email
    subject = "QA Received Attachment Verification"

    message = MIMEMultipart()
    message["to"] = recipient
    message["subject"] = subject

    message.attach(
        MIMEText("Testing attachment retrieval from an inbox email.")
    )

    attachment = MIMEApplication(
        attachment_content,
        _subtype="octet-stream"
    )

    attachment.add_header(
        "Content-Disposition",
        "attachment",
        filename=attachment_filename
    )

    message.attach(attachment)

    encoded_message = base64.urlsafe_b64encode(
        message.as_bytes()
    ).decode()

    # Send to the controlled test account
    sent_message = service.users().messages().send(
        userId="me",
        body={"raw": encoded_message}
    ).execute()

    print("Test email sent. ID:", sent_message["id"])

    # Find the email in Inbox
    query = f'in:inbox to:{recipient} subject:"{subject}"'

    results = service.users().messages().list(
        userId="me",
        q=query,
        maxResults=10
    ).execute()

    messages = results.get("messages", [])

    assert messages, (
        "The test email was not found in Inbox. "
        "Self-sent messages may not always appear as Inbox messages."
    )

    received_message_id = messages[0]["id"]

    # Retrieve the inbox email
    received_message = service.users().messages().get(
        userId="me",
        id=received_message_id,
        format="full"
    ).execute()

    assert "INBOX" in received_message.get("labelIds", []), (
        "The retrieved email is not in Inbox"
    )

    payload = received_message.get("payload", {})
    parts = get_all_parts(payload)

    matching_parts = [
        part for part in parts
        if part.get("filename") == attachment_filename
    ]

    assert matching_parts, "Expected attachment was not found"

    attachment_body = matching_parts[0].get("body", {})

    if attachment_body.get("data"):
        downloaded_content = decode_attachment(
            attachment_body["data"]
        )

    elif attachment_body.get("attachmentId"):
        attachment_data = (
            service.users().messages().attachments().get(
                userId="me",
                messageId=received_message_id,
                id=attachment_body["attachmentId"]
            ).execute()
        )

        downloaded_content = decode_attachment(
            attachment_data["data"]
        )

    else:
        raise AssertionError("Attachment data was unavailable")

    # Save downloaded file locally for verification
    downloaded_file = tmp_path / attachment_filename
    downloaded_file.write_bytes(downloaded_content)

    assert downloaded_file.read_bytes() == attachment_content

    print("Email verified in Inbox.")
    print("Attachment downloaded from Inbox.")
    print("Attachment content validated.")
    