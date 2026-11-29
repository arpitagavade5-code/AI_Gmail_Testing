from playwright.sync_api import expect


def test_gmail_opens_successfully(page):
    page.goto("https://mail.google.com", wait_until="domcontentloaded")

    assert "accounts.google.com" in page.url

    print("Google sign-in page reached successfully.")
    print("Current URL:", page.url)