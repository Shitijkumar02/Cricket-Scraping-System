from scrappers.utils import BrowserManager


class MatchInfoScraper:

    def scrape(self, match_url):

        with BrowserManager(headless=False) as page:

            page.goto(
                match_url,
                wait_until="networkidle"
            )

            page.wait_for_timeout(3000)

            title = page.title()

            print(title)

            page_text = page.locator("body").inner_text()

            with open(
                "match_info_output.txt",
                "w",
                encoding="utf-8"
            ) as f:
                f.write(page_text)

            print("Match info saved to file")

            html = page.content()

            with open(
                "match_page.html",
                "w",
                encoding="utf-8"
            ) as f:
                f.write(html)

            print("HTML saved")
            match_id = match_url.split("match-updates-")[-1].split("/")[0]
            return {
                "match_id": match_id,
                "url": match_url,
                "title": title,
                "raw_text": page_text
            }