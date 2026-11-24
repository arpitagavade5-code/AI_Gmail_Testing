
from pathlib import Path

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

TOKEN_FILE = Path(__file__).parent.parent / "auth" / "token.json"

SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly",
    "https://www.googleapis.com/auth/gmail.send",
    "https://www.googleapis.com/auth/gmail.modify"
]


def test_create_and_apply_label():
    creds = Credentials.from_authorized_user_file(
        str(TOKEN_FILE), SCOPES
    )

    service = build("gmail", "v1", credentials=creds)

    label_name = "QA_AGENT_TEST"

    # Check whether the label already exists
    existing_labels = service.users().labels().list(
        userId="me"
    ).execute().get("labels", [])

    label = next(
        (l for l in existing_labels if l["name"] == label_name),
        None
    )

    # Create label if it doesn't exist
    if label is None:
        label = service.users().labels().create(
            userId="me",
            body={
                "name": label_name,
                "labelListVisibility": "labelShow",
                "messageListVisibility": "show"
            }
        ).execute()

    label_id = label["id"]

    print(f"\nLabel ready: {label_name}")

    # Find our test email
    results = service.users().messages().list(
        userId="me",
        q="in:inbox subject:QA Automation Test Email",
        maxResults=1
    ).execute()

    messages = results.get("messages", [])

    assert messages, "QA test email not found"

    message_id = messages[0]["id"]

    # Apply label
    service.users().messages().modify(
        userId="me",
        id=message_id,
        body={"addLabelIds": [label_id]}
    ).execute()

    # Verify label
    updated_message = service.users().messages().get(
        userId="me",
        id=message_id,
        format="minimal"
    ).execute()

    assert label_id in updated_message.get("labelIds", [])

    print("Label applied and verified successfully!")
