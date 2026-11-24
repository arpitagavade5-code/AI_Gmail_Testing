
from pathlib import Path

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

TOKEN_FILE = Path(__file__).parent.parent / "auth" / "token.json"
SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]


def test_gmail_labels():
    creds = Credentials.from_authorized_user_file(
        str(TOKEN_FILE), SCOPES
    )

    service = build("gmail", "v1", credentials=creds)

    results = service.users().labels().list(
        userId="me"
    ).execute()

    labels = results.get("labels", [])
    label_names = [label["name"] for label in labels]

    print("\nGmail labels:", label_names)

    assert "INBOX" in label_names, "Inbox label not found"
    assert "SENT" in label_names, "Sent label not found"

    print("Inbox and Sent labels verified successfully!")
