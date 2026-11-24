
from playwright.sync_api import expect


def test_gmail_opens_successfully(page):
    page.goto("https://mail.google.com")

    expect(page).to_have_title("Gmail")
