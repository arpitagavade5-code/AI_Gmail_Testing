
from pathlib import Path

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build


TOKEN_FILE = Path(__file__).parent.parent / "auth" / "token.json"

SCOPES = [
    "https://www.googleapis.com/auth/gmail.modify",
]

def test_gmail_language_settings():

    assert TOKEN_FILE.exists(), "Gmail token file not found"

    creds = Credentials.from_authorized_user_file(
        str(TOKEN_FILE), SCOPES
    )

    service = build("gmail", "v1", credentials=creds)

    settings = service.users().settings().getLanguage(
        userId="me"
    ).execute()

    assert isinstance(settings, dict), (
        "Gmail language settings response is invalid"
    )

    print("Gmail language settings retrieved successfully.")
    print("Settings response:", settings)
