from scrappers.utils import BrowserManager


class ScorecardScraper:

    def scrape(self, scorecard_url):

        with BrowserManager(headless=False) as page:

            page.goto(
                scorecard_url,
                wait_until="networkidle"
            )

            page.wait_for_timeout(3000)

            text = page.locator("body").inner_text()

            match_id = scorecard_url.split("match-updates-")[-1].split("/")[0]

            return {
                "match_id": match_id,
                "url": scorecard_url,
                "raw_text": text
            }