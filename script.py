import re
from playwright.sync_api import Playwright, sync_playwright, expect


def run(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.amazon.co.jp/")
    page.get_by_role("link", name="Nintendo Switch 2(日本語・国内専用)", exact=True).click()
    page.locator("#corePriceDisplay_desktop_feature_div").get_by_text("49,980", exact=True).click()
    page.locator("body").press("ControlOrMeta+Shift+;")
    page.locator("body").press("ControlOrMeta+Shift+;")
    page.locator("#productTitle").click()
    page.get_by_role("button", name="Nintendo Switch 2(日本語・国内専用)").click(button="right")
    page.get_by_label("2+").click()
    page.get_by_label("2+").click()
    page.get_by_label("1+").click()
    page.locator("#a-autoid-5").get_by_label("").click()
    page.close()

    # ---------------------
    context.close()
    browser.close()


with sync_playwright() as playwright:
    run(playwright)
