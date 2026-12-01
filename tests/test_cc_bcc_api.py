
import base64
from pathlib import Path
from email.mime.text import MIMEText

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly",
    "https://www.googleapis.com/auth/gmail.send",
    "https://www.googleapis.com/auth/gmail.modify"
]

BASE_DIR = Path(__file__).resolve().parent.parent
TOKEN_FILE = BASE_DIR / "auth" / "token.json"


def test_send_email_with_cc_bcc():

    creds = Credentials.from_authorized_user_file(
        str(TOKEN_FILE), SCOPES
    )

    service = build("gmail", "v1", credentials=creds)

    # Dedicated test Gmail account
    test_email = "agenticai1408@gmail.com"

    message = MIMEText(
        "This is an automated CC and BCC testing email."
    )

    message["To"] = test_email
    message["Cc"] = test_email
    message["Bcc"] = test_email
    message["Subject"] = "QA CC BCC Automation Test"

    encoded_message = base64.urlsafe_b64encode(
        message.as_bytes()
    ).decode()

    body = {"raw": encoded_message}

    sent_message = service.users().messages().send(
        userId="me",
        body=body
    ).execute()

    message_id = sent_message["id"]

    print("\nEmail sent with CC and BCC.")

    # Retrieve the sent email
    retrieved_message = service.users().messages().get(
        userId="me",
        id=message_id,
        format="full"
    ).execute()

    # Verify email is in Sent folder
    label_ids = retrieved_message.get("labelIds", [])
    assert "SENT" in label_ids, "Email not found in Sent folder"

    print("Sent folder verification passed.")

    # Verify recipient headers
    headers = retrieved_message["payload"]["headers"]

    header_dict = {
        header["name"].lower(): header["value"]
        for header in headers
    }

    assert test_email in header_dict.get("to", "")
    assert test_email in header_dict.get("cc", "")
    assert test_email in header_dict.get("bcc", "")

    print("To recipient verified.")
    print("CC recipient verified.")
    print("BCC recipient verified.")
    print("E2E Scenario 1 validation completed.")
