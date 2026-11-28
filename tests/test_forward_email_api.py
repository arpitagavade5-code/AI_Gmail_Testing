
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


def test_forward_email():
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
        format="full"
    ).execute()

    headers = original.get("payload", {}).get("headers", [])

    header_map = {
        h["name"].lower(): h["value"]
        for h in headers
    }

    subject = header_map.get("subject", "Email")

    # Extract the original email body
    payload = original.get("payload", {})
    body_data = payload.get("body", {}).get("data")

    if not body_data:
        for part in payload.get("parts", []):
            if part.get("mimeType") == "text/plain":
                body_data = part.get("body", {}).get("data")
                if body_data:
                    break

    original_body = ""

    if body_data:
        original_body = base64.urlsafe_b64decode(
            body_data
        ).decode("utf-8", errors="replace")

    forwarded_content = (
        "---------- Forwarded message ----------\n"
        f"Subject: {subject}\n\n"
        f"{original_body}"
    )

    forward = MIMEText(forwarded_content)

    forward["to"] = "agenticai1408@gmail.com"
    forward["subject"] = "Fwd: " + subject

    encoded_message = base64.urlsafe_b64encode(
        forward.as_bytes()
    ).decode()

    sent_message = service.users().messages().send(
        userId="me",
        body={"raw": encoded_message}
    ).execute()

    print("\nForward email sent successfully!")
    print("Forward Message ID:", sent_message["id"])

    # Verify that the forwarded message exists in Sent
    sent_check = service.users().messages().get(
        userId="me",
        id=sent_message["id"],
        format="metadata",
        metadataHeaders=["Subject", "To"]
    ).execute()

    sent_headers = sent_check.get("payload", {}).get("headers", [])

    sent_header_map = {
        h["name"].lower(): h["value"]
        for h in sent_headers
    }

    assert sent_header_map.get("to") == "agenticai1408@gmail.com"
    assert sent_check["id"] == sent_message["id"]

    print("Forwarded email verified in Gmail!")
