
from pathlib import Path
from email.mime.text import MIMEText
import base64

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build


PROJECT_DIR = Path(__file__).resolve().parent.parent
TOKEN_FILE = PROJECT_DIR / "auth" / "token.json"

SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly",
    "https://www.googleapis.com/auth/gmail.send"
]

TEST_SUBJECT = "QA Automation Test Email"

REPLY_ALL_BODY = (
    "This is an automated Reply All created by our Gmail QA project."
)


def get_gmail_service():

    assert TOKEN_FILE.exists(), "Gmail token file not found"

    creds = Credentials.from_authorized_user_file(
        str(TOKEN_FILE), SCOPES
    )

    return build("gmail", "v1", credentials=creds)


def get_original_email(service):

    results = service.users().messages().list(
        userId="me",
        q=f'in:sent subject:"{TEST_SUBJECT}"',
        maxResults=20
    ).execute()

    messages = results.get("messages", [])

    for message in messages:

        original = service.users().messages().get(
            userId="me",
            id=message["id"],
            format="metadata",
            metadataHeaders=[
                "Subject", "To", "Cc", "Message-ID"
            ]
        ).execute()

        headers = original.get(
            "payload", {}
        ).get("headers", [])

        header_map = {
            h["name"].lower(): h["value"]
            for h in headers
        }

        if header_map.get("subject") == TEST_SUBJECT:
            return original, header_map

    raise AssertionError("Original test email not found")


def test_reply_all_to_email():

    service = get_gmail_service()

    # Step 1: Find original email
    original, headers = get_original_email(service)

    original_to = headers.get("to")
    original_cc = headers.get("cc")
    original_message_id = headers.get("message-id")
    thread_id = original["threadId"]

    assert original_to, "Original To recipient not found"
    assert original_message_id, "Original Message-ID not found"

    print("\nStep 1 Passed: Original email found")

    # Step 2: Prepare Reply All
    reply = MIMEText(REPLY_ALL_BODY)

    reply["to"] = original_to

    if original_cc:
        reply["cc"] = original_cc

    reply["subject"] = "Re: " + TEST_SUBJECT
    reply["In-Reply-To"] = original_message_id
    reply["References"] = original_message_id

    encoded_message = base64.urlsafe_b64encode(
        reply.as_bytes()
    ).decode()

    # Step 3: Send Reply All in the original thread
    sent_reply = service.users().messages().send(
        userId="me",
        body={
            "raw": encoded_message,
            "threadId": thread_id
        }
    ).execute()

    print("Step 2 Passed: Reply All sent")

    # Step 4: Verify thread ID
    assert sent_reply["threadId"] == thread_id, (
        "Reply All does not belong to original thread"
    )

    print("Step 3 Passed: Thread ID verified")

    # Step 5: Verify Reply All recipients
    reply_message = service.users().messages().get(
        userId="me",
        id=sent_reply["id"],
        format="metadata",
        metadataHeaders=["Subject", "To", "Cc"]
    ).execute()

    reply_headers = reply_message.get(
        "payload", {}
    ).get("headers", [])

    reply_header_map = {
        h["name"].lower(): h["value"]
        for h in reply_headers
    }

    assert reply_header_map.get("to") == original_to, (
        "Reply All To recipient verification failed"
    )

    if original_cc:
        assert reply_header_map.get("cc") == original_cc, (
            "Reply All CC recipient verification failed"
        )

    assert reply_header_map.get(
        "subject", ""
    ).lower().startswith("re:"), (
        "Reply All subject verification failed"
    )

    # Step 6: Verify conversation
    thread = service.users().threads().get(
        userId="me",
        id=thread_id,
        format="full"
    ).execute()

    assert len(thread.get("messages", [])) >= 2, (
        "Reply All was not found in original conversation"
    )

    print("Step 4 Passed: Reply All recipients verified")
    print("Step 5 Passed: Conversation verified")

    print("\nREPLY ALL TEST PASSED")
