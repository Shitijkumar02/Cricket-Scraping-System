from scrappers.scorecard_scraper import ScorecardScraper
from database.connection import MongoDB
from database.repositories import MatchRepository

db = MongoDB.connect()

repo = MatchRepository(db)

scraper = ScorecardScraper()

data = scraper.scrape(
    "https://crex.com/cricket-live-score/bb-vs-nmp-5th-match-mumbai-t20-league-2026-match-updates-125X/match-scorecard"
)

print(type(data))
print(data)

repo.save_scorecard(data)

print("Scorecard saved to MongoDB")