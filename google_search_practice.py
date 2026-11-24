from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    # Step 1: Open Google
    page.goto("https://www.google.com")

    # Step 2: Locate the search box
    search_box = page.locator('textarea[name="q"], input[name="q"]').first

    # Step 3: Enter search text
    search_box.fill("Playwright automation testing")

    # Step 4: Press Enter
    search_box.press("Enter")

    # Step 5: Verify search results
    expect(page.locator("#search")).to_be_visible()

    print("Test Passed: Search results are visible!")

    browser.close()