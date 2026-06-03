from scrappers.utils import BrowserManager

with BrowserManager(headless=False) as page:
    page.goto("https://google.com")

    print(page.title())