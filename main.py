from database.connection import MongoDB
from database.repositories import MatchRepository
from scrappers.schedule_scraper import ScheduleScraper


def main():

    MongoDB.connect()

    repo = MatchRepository()

    scraper = ScheduleScraper()

    matches = scraper.scrape()

    for match in matches:

        repo.upsert_match(match)

        print(
            f"Saved {match['match_id']}"
        )

    MongoDB.close()


if __name__ == "__main__":
    main()