from dotenv import load_dotenv
import os

load_dotenv()

# MongoDB
MONGO_URI = os.getenv(
    "MONGO_URI",
    "mongodb://localhost:27017"
)

DATABASE_NAME = os.getenv(
    "DATABASE_NAME",
    "cricket_scraper"
)

# Redis / Celery
REDIS_URL = os.getenv(
    "REDIS_URL",
    "redis://localhost:6379/0"
)

# Scraper Settings
HEADLESS = os.getenv(
    "HEADLESS",
    "True"
).lower() == "true"

REQUEST_TIMEOUT = int(
    os.getenv(
        "REQUEST_TIMEOUT",
        "30000"
    )
)

# URLs
CREX_SCHEDULE_URL = (
    "https://crex.com/fixtures/match-list"
)