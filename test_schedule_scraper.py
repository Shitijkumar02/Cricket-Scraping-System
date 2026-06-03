from scrappers.schedule_scraper import ScheduleScraper

scraper = ScheduleScraper()

matches = scraper.scrape()

for match in matches[:10]:
    print(match)

print(f"Total Matches: {len(matches)}")