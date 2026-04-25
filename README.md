# Job Radar — Pune 🎯

A Python + Selenium scraper that automatically hunts SDET/Automation jobs 
in Pune and saves them to a structured CSV report.

Built as a real-world portfolio project while actively transitioning 
from 10 years of manual QA to an SDET role.

---

## What It Does

- Scrapes Naukri.com for Selenium/Python QA jobs in Pune
- Extracts: Job Title, Company, Experience, Location, Posted Date, Link
- Saves results to CSV with automatic deduplication
- Configurable: change keyword, location, and page count in one file

---

## Tech Stack

- Python 3.x
- Selenium 4 + WebDriver Manager
- Pandas
- Pytest (coming soon)

---

## Project Structure
job-radar-pune/
├── scrapers/
│   └── naukri_scraper.py   # Core browser automation
├── storage/
│   └── save.py             # CSV persistence with dedup
├── reports/                # Output directory (gitignored)
├── config.py               # Search settings
└── main.py                 # Entry point   


---

## How To Run

```bash
# 1. Clone the repo
git clone https://github.com/madhavspai/job-radar-pune.git
cd job-radar-pune

# 2. Create virtual environment
python3 -m venv venv
source venv/bin/activate

# 3. Install dependencies
pip install selenium webdriver-manager pandas

# 4. Configure your search
# Edit config.py — change keyword, location, pages

# 5. Run
python main.py
```

---

## Sample Output

| Title | Company | Experience | Posted |
|---|---|---|---|
| Automation Tester (SDET) | Siemens | 5-8 Yrs | 3+ weeks ago |
| Python Automation Test Engineer | LTIMindtree | 6-8 Yrs | 1 week ago |
| Automation Test Engineer | Barclays | 3-11 Yrs | 3 weeks ago |

---

## Roadmap

- [x] Naukri scraper with pagination
- [x] CSV export with deduplication
- [ ] Email extraction from JD pages
- [ ] GitHub Actions daily schedule
- [ ] Playwright migration