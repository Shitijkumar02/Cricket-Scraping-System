# Cricket Scraping System

## Overview

Cricket Scraping System is a Python-based web scraping application that extracts cricket match data from CREX using Playwright and stores the scraped data in MongoDB.

The system is designed with a modular architecture and supports scraping:

* Match Schedule
* Match Information
* Live Match Data
* Match Scorecards

All scraped data is stored in MongoDB collections for further processing and analysis.

---

## Features

* Schedule Scraper
* Match Info Scraper
* Live Match Scraper
* Scorecard Scraper
* MongoDB Integration
* Modular Project Structure
* Browser Automation using Playwright

---

## Tech Stack

* Python 3.11+
* Playwright
* MongoDB
* PyMongo

---

## Project Structure

```text
Cricket-Scraping-System
│
├── database/
│   ├── connection.py
│   └── repositories.py
│
├── models/
│
├── scrappers/
│   ├── schedule_scraper.py
│   ├── match_info_scraper.py
│   ├── live_scraper.py
│   ├── scorecard_scraper.py
│   └── utils.py
│
├── tasks/
│
├── logs/
│
├── main.py
├── requirements.txt
└── README.md
```

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd Cricket-Scraping-System
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Install Playwright Browsers

```bash
playwright install
```

---

## MongoDB Configuration

Connection URI:

```text
mongodb://localhost:27017
```

Database:

```text
cricket_scraper
```

Collections:

```text
matches
match_info
live_scores
scorecards
```

---

## Running the Project

Run the main scraper:

```bash
python main.py
```

Run individual tests:

```bash
python test_schedule_scraper.py
python test_match_info.py
python test_live.py
python test_scorecard.py
```

---

## Data Stored

The application stores scraped data in the following MongoDB collections:

| Collection  | Description                 |
| ----------- | --------------------------- |
| matches     | Match schedule and URLs     |
| match_info  | Match information page data |
| live_scores | Live match data             |
| scorecards  | Match scorecard data        |

---

## Future Improvements

* Squad Scraper Implementation
* Celery-based Scheduled Scraping
* Structured Data Parsing
* Automated Match Monitoring
* API Layer for Data Access

---

## Author

Shitij Kumar
B.Tech Student | Python Developer
