from database.connection import MongoDB
from database.repositories import MatchRepository

MongoDB.connect()

repo = MatchRepository()

repo.upsert_match(
    {
        "match_id": "123",
        "team1": "India",
        "team2": "Australia"
    }
)

match = repo.get_match("123")

print(match)

MongoDB.close()