from pathlib import Path
from playwright.sync_api import expect


def test_search_functionality(page):
    demo_path = Path(__file__).parent / "demo.html"
    page.goto(demo_path.resolve().as_uri())

    page.locator("#search").fill("Playwright automation testing")
    page.locator("#searchButton").click()

    expect(page.locator("#result")).to_have_text(
        "You searched for: Playwright automation testing"
    )


def test_search_different_text(page):
    demo_path = Path(__file__).parent / "demo.html"
    page.goto(demo_path.resolve().as_uri())

    page.locator("#search").fill("Gmail testing")
    page.locator("#searchButton").click()

    expect(page.locator("#result")).to_have_text(
        "You searched for: Gmail testing"
    )


def test_empty_search(page):
    demo_path = Path(__file__).parent / "demo.html"
    page.goto(demo_path.resolve().as_uri())

    page.locator("#search").fill("")
    page.locator("#searchButton").click()

    expect(page.locator("#result")).to_have_text(
        "Please enter search text"
    )