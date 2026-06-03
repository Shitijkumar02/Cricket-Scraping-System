from scrappers.utils import BrowserManager


class ScheduleScraper:

    def scrape(self):

        with BrowserManager(headless=False) as page:

            page.goto(
                "https://crex.com/schedule",
                wait_until="networkidle"
            )

            page.wait_for_timeout(5000)

            print("TITLE:", page.title())
            print("URL:", page.url)

            links = page.locator("a")
            total = links.count()

            print(f"Total links: {total}")

            matches = []

            for i in range(total):

                try:
                    href = links.nth(i).get_attribute("href")

                    if href and "/cricket-live-score/" in href:

                        match_url = f"https://crex.com{href}"

                        match_id = href.split("-")[-1]

                        matches.append(
                            {
                                "match_id": match_id,
                                "match_url": match_url
                            }
                        )

                except Exception:
                    pass

            print(f"Found {len(matches)} matches")

            return matches