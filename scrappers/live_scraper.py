from scrappers.utils import BrowserManager


class LiveScraper:

    def scrape(self, live_url):

        with BrowserManager(headless=False) as page:

            page.goto(
                live_url,
                wait_until="networkidle"
            )

            page.wait_for_timeout(5000)

            text = page.locator("body").inner_text()

            with open(
                "live_output.txt",
                "w",
                encoding="utf-8"
            ) as f:
                f.write(text)

            print("Live data saved")
            match_id = live_url.split("match-updates-")[-1].split("/")[0]
            return {
                "match_id": match_id,
                "url": live_url,
                "raw_text": text
            }