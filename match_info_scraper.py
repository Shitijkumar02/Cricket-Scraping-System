import re

from scrappers.utils import BrowserManager


class MatchInfoScraper:

    def scrape(self, match_url):

        with BrowserManager(headless=True) as page:

            page.goto(
                match_url,
                wait_until="networkidle"
            )

            page.wait_for_timeout(3000)

            text = page.locator("body").inner_text()

            return {
                "raw_text": text
            }