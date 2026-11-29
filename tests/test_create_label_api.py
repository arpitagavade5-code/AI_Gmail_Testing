
from pathlib import Path

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build


TOKEN_FILE = (
    Path(__file__).parent.parent
    / "auth"
    / "token.json"
)

SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly",
    "https://www.googleapis.com/auth/gmail.send",
    "https://www.googleapis.com/auth/gmail.modify"
]


def test_create_apply_archive_and_verify_label():

    # Step 1: Connect to Gmail API
    assert TOKEN_FILE.exists(), "Gmail token file not found"

    creds = Credentials.from_authorized_user_file(
        str(TOKEN_FILE), SCOPES
    )

    service = build(
        "gmail",
        "v1",
        credentials=creds
    )

    print("\nStep 1 Passed: Connected to Gmail API")

    # Step 2: Find or create custom label
    label_name = "QA_AGENT_TEST"

    existing_labels = service.users().labels().list(
        userId="me"
    ).execute().get("labels", [])

    label = next(
        (
            item for item in existing_labels
            if item["name"] == label_name
        ),
        None
    )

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

    print(f"Step 2 Passed: Label ready - {label_name}")

    # Step 3: Find an unlabelled test email in Inbox
    results = service.users().messages().list(
        userId="me",
        q=(
            'in:inbox '
            'subject:"QA Automation Test Email" '
            '-label:QA_AGENT_TEST'
        ),
        maxResults=10
    ).execute()

    messages = results.get("messages", [])

    assert messages, (
        "No unlabelled QA test email found in Inbox"
    )

    message_id = messages[0]["id"]

    print("Step 3 Passed: Test email found")

    # Step 4: Apply custom label
    service.users().messages().modify(
        userId="me",
        id=message_id,
        body={
            "addLabelIds": [label_id]
        }
    ).execute()

    updated_message = service.users().messages().get(
        userId="me",
        id=message_id,
        format="minimal"
    ).execute()

    assert label_id in updated_message.get(
        "labelIds", []
    ), "Custom label was not applied"

    print("Step 4 Passed: Custom label applied")

    # Step 5: Archive email
    service.users().messages().modify(
        userId="me",
        id=message_id,
        body={
            "removeLabelIds": ["INBOX"]
        }
    ).execute()

    archived_message = service.users().messages().get(
        userId="me",
        id=message_id,
        format="minimal"
    ).execute()

    assert "INBOX" not in archived_message.get(
        "labelIds", []
    ), "Email was not archived"

    print("Step 5 Passed: Email archived successfully")

    # Step 6: Verify email through custom label
    label_results = service.users().messages().list(
        userId="me",
        q=f"label:{label_name}",
        maxResults=100
    ).execute()

    labelled_messages = label_results.get(
        "messages", []
    )

    labelled_message_ids = [
        message["id"]
        for message in labelled_messages
    ]

    assert message_id in labelled_message_ids, (
        "Archived email was not found through custom label"
    )

    print("Step 6 Passed: Archived email found through label")

    print("\n====================================")
    print("SCENARIO 4 PASSED")
    print("Create Label")
    print("Apply Label")
    print("Archive Email")
    print("Verify Email Through Label")
    print("====================================")
