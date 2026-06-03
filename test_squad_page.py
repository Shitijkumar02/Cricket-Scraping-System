from scrappers.utils import BrowserManager

with BrowserManager(headless=False) as page:

    page.goto(
        "https://crex.com/series/sri-lanka-tour-of-west-indies-2026-2GF/team-squad",
        wait_until="networkidle"
    )

    page.wait_for_timeout(5000)

    text = page.locator("body").inner_text()

    with open(
        "squad_output.txt",
        "w",
        encoding="utf-8"
    ) as f:
        f.write(text)

    print("saved")