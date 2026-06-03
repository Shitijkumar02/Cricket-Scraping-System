from scrappers.match_info_scraper import MatchInfoScraper
from database.connection import MongoDB
from database.repositories import MatchRepository

db = MongoDB.connect()

repo = MatchRepository(db)

scraper = MatchInfoScraper()

data = scraper.scrape(
    "https://crex.com/cricket-live-score/sl-vs-wi-1st-odi-sri-lanka-tour-of-west-indies-2026-match-updates-11EH/match-details"
)

repo.save_match_info(data)

print("Saved to MongoDB")