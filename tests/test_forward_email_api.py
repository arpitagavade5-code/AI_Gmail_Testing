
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
TEST_RECIPIENT = "agenticai1408@gmail.com"


def get_gmail_service():

    assert TOKEN_FILE.exists(), "Gmail token file not found"

    creds = Credentials.from_authorized_user_file(
        str(TOKEN_FILE), SCOPES
    )

    return build("gmail", "v1", credentials=creds)


def extract_email_body(payload):

    body_data = payload.get("body", {}).get("data")

    if body_data:
        decoded = base64.urlsafe_b64decode(
            body_data + "=" * (-len(body_data) % 4)
        )
        return decoded.decode("utf-8", errors="replace")

    for part in payload.get("parts", []):

        if part.get("mimeType") == "text/plain":
            body_data = part.get("body", {}).get("data")

            if body_data:
                decoded = base64.urlsafe_b64decode(
                    body_data + "=" * (-len(body_data) % 4)
                )
                return decoded.decode(
                    "utf-8", errors="replace"
                )

        if part.get("parts"):
            nested_body = extract_email_body(part)

            if nested_body:
                return nested_body

    return ""


def test_forward_email():

    service = get_gmail_service()

    # Step 1: Find original test email
    results = service.users().messages().list(
        userId="me",
        q=f'in:sent subject:"{TEST_SUBJECT}"',
        maxResults=20
    ).execute()

    messages = results.get("messages", [])

    assert messages, "Original test email not found in Sent"

    original = None

    for message in messages:

        candidate = service.users().messages().get(
            userId="me",
            id=message["id"],
            format="full"
        ).execute()

        headers = candidate.get(
            "payload", {}
        ).get("headers", [])

        subject = next(
            (
                h["value"] for h in headers
                if h["name"].lower() == "subject"
            ),
            ""
        )

        if subject == TEST_SUBJECT:
            original = candidate
            break

    assert original, "Exact original test email not found"

    print("\nStep 1 Passed: Original email found")

    # Step 2: Extract original email content
    original_headers = original.get(
        "payload", {}
    ).get("headers", [])

    original_subject = next(
        (
            h["value"] for h in original_headers
            if h["name"].lower() == "subject"
        ),
        TEST_SUBJECT
    )

    original_body = extract_email_body(
        original.get("payload", {})
    )

    assert original_body.strip(), (
        "Original email body is empty"
    )

    print("Step 2 Passed: Original email content extracted")

    # Step 3: Prepare forwarded email
    forwarded_content = (
        "---------- Forwarded message ----------\n"
        f"Subject: {original_subject}\n\n"
        f"{original_body}"
    )

    forward = MIMEText(forwarded_content)

    forward["to"] = TEST_RECIPIENT
    forward["subject"] = "Fwd: " + original_subject

    encoded_message = base64.urlsafe_b64encode(
        forward.as_bytes()
    ).decode()

    # Step 4: Send forwarded email
    sent_message = service.users().messages().send(
        userId="me",
        body={"raw": encoded_message}
    ).execute()

    print("Step 3 Passed: Forward email sent")

    # Step 5: Retrieve forwarded email
    sent_check = service.users().messages().get(
        userId="me",
        id=sent_message["id"],
        format="full"
    ).execute()

    sent_headers = sent_check.get(
        "payload", {}
    ).get("headers", [])

    sent_header_map = {
        h["name"].lower(): h["value"]
        for h in sent_headers
    }

    # Step 6: Verify recipient and subject
    assert (
        sent_header_map.get("to", "").lower()
        == TEST_RECIPIENT.lower()
    ), "Forward recipient verification failed"

    assert sent_header_map.get(
        "subject", ""
    ).startswith("Fwd:"), "Forward subject verification failed"

    print("Step 4 Passed: Forward recipient and subject verified")

    # Step 7: Verify forwarded content
    forwarded_body = extract_email_body(
        sent_check.get("payload", {})
    )

    assert original_body.strip() in forwarded_body, (
        "Original email content was not preserved in forward"
    )

    print("Step 5 Passed: Original content verified")

    print("\nFORWARD EMAIL TEST PASSED")
