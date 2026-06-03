from scrappers.live_scraper import LiveScraper
from database.connection import MongoDB
from database.repositories import MatchRepository

db = MongoDB.connect()

repo = MatchRepository(db)

scraper = LiveScraper()

data = scraper.scrape(
    "https://crex.com/cricket-live-score/bb-vs-nmp-5th-match-mumbai-t20-league-2026-match-updates-125X"
)
print(type(data))
print(data)

repo.save_live_score(data)

print("Live saved")