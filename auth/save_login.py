from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)

    context = browser.new_context()
    page = context.new_page()

    page.goto("https://accounts.google.com", wait_until="domcontentloaded", timeout=60000)

    input("Log in to your test Gmail account. Press Enter after login...")

    context.storage_state(path="auth/gmail_state.json")

    print("Login session saved successfully!")

    browser.close()