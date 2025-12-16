import re
from playwright.sync_api import Playwright, sync_playwright, expect


def run(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://only.digital/company")
    page.get_by_text("Начать проектbedptgvkTelegram").click()
    expect(page.locator("footer")).to_be_visible()
    page.locator("footer").get_by_role("button", name="Начать проект").click()
    page.get_by_role("button", name="Закрыть").click()

    # ---------------------
    context.close()
    browser.close()


with sync_playwright() as playwright:
    run(playwright)
