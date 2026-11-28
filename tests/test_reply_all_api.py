
from pathlib import Path
from email.mime.text import MIMEText
import base64

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

TOKEN_FILE = Path(__file__).parent.parent / "auth" / "token.json"

SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly",
    "https://www.googleapis.com/auth/gmail.send"
]


def test_reply_all_to_email():
    creds = Credentials.from_authorized_user_file(
        str(TOKEN_FILE), SCOPES
    )

    service = build("gmail", "v1", credentials=creds)

    results = service.users().messages().list(
        userId="me",
        q="in:sent subject:QA Automation Test Email",
        maxResults=1
    ).execute()

    messages = results.get("messages", [])

    assert messages, "Original test email not found in Sent"

    original = service.users().messages().get(
        userId="me",
        id=messages[0]["id"],
        format="metadata",
        metadataHeaders=["Subject", "To", "Cc", "Message-ID"]
    ).execute()

    headers = original.get("payload", {}).get("headers", [])

    header_map = {
        h["name"].lower(): h["value"]
        for h in headers
    }

    recipient = header_map.get("to")
    cc = header_map.get("cc")
    subject = header_map.get("subject", "Email")
    original_message_id = header_map.get("message-id")
    thread_id = original["threadId"]

    assert recipient, "Original To recipient not found"

    reply = MIMEText(
        "This is an automated Reply All created by our Gmail QA project."
    )

    reply["to"] = recipient

    if cc:
        reply["cc"] = cc

    reply["subject"] = "Re: " + subject

    if original_message_id:
        reply["In-Reply-To"] = original_message_id
        reply["References"] = original_message_id

    encoded_message = base64.urlsafe_b64encode(
        reply.as_bytes()
    ).decode()

    body = {
        "raw": encoded_message,
        "threadId": thread_id
    }

    sent_reply = service.users().messages().send(
        userId="me", body=body
    ).execute()

    print("\nReply All sent successfully!")
    print("Thread ID:", sent_reply["threadId"])
    print("Reply Message ID:", sent_reply["id"])

    assert sent_reply["threadId"] == thread_id
