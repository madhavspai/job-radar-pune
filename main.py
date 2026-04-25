from config import SEARCH_KEYWORD, SEARCH_LOCATION, MAX_PAGES, OUTPUT_FILE
from scrapers.naukri_scraper import scrape_naukri
from storage.save import save_to_csv


def main():
    print("=" * 50)
    print("  JOB RADAR — PUNE")
    print(f"  Keyword : {SEARCH_KEYWORD}")
    print(f"  Location: {SEARCH_LOCATION}")
    print(f"  Pages   : {MAX_PAGES}")
    print("=" * 50)

    jobs = scrape_naukri(
        keyword=SEARCH_KEYWORD,
        location=SEARCH_LOCATION,
        max_pages=MAX_PAGES
    )

    save_to_csv(jobs, OUTPUT_FILE)

    if jobs:
        print("\n📋 Preview (first 5 jobs):")
        for job in jobs[:5]:
            print(f"\n   {job['title']}")
            print(f"   {job['company']} | {job['experience']} | {job['posted']}")
            print(f"   🔗 {job['link']}")


if __name__ == "__main__":
    main()