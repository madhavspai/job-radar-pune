from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, TimeoutException
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time


def get_driver():
    options = webdriver.ChromeOptions()
    # options.add_argument("--headless")  # uncomment when you're happy with results
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--start-maximized")
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    return driver


def scrape_naukri(keyword, location, max_pages=3):
    driver = get_driver()
    all_jobs = []

    for page in range(1, max_pages + 1):
        url = (
            f"https://www.naukri.com/"
            f"{keyword.replace(' ', '-')}-jobs-in-{location}-{page}"
        )
        print(f"\n🔍 Scraping page {page}: {url}")
        driver.get(url)

        # Wait for job cards to appear
        try:
            WebDriverWait(driver, 20).until(
                EC.presence_of_all_elements_located(
                    (By.CSS_SELECTOR, "div.srp-jobtuple-wrapper")
                )
            )
        except TimeoutException:
            print(f"⚠️  Page {page} timed out. Stopping.")
            break

        # Scroll to trigger lazy loading
        driver.execute_script("window.scrollTo(0, 3000)")
        time.sleep(3)

        cards = driver.find_elements(By.CSS_SELECTOR, "div.srp-jobtuple-wrapper")
        print(f"   Found {len(cards)} job cards")

        for card in cards:
            job = extract_job_details(card)
            if job:
                all_jobs.append(job)

    driver.quit()
    print(f"\n✅ Done. Total jobs collected: {len(all_jobs)}")
    return all_jobs


def extract_job_details(card):
    try:
        title   = safe_get_text(card, By.CSS_SELECTOR, "a.title")
        company = safe_get_text(card, By.CSS_SELECTOR, "a.comp-name")
        exp     = safe_get_text(card, By.CSS_SELECTOR, "span.expwdth")
        loc     = safe_get_text(card, By.CSS_SELECTOR, "span.locWdth")
        posted  = safe_get_text(card, By.CSS_SELECTOR, "span.job-post-day")

        try:
            link = card.find_element(
                By.CSS_SELECTOR, "a.title"
            ).get_attribute("href")
        except NoSuchElementException:
            link = "N/A"

        return {
            "title":      title,
            "company":    company,
            "experience": exp,
            "location":   loc,
            "posted":     posted,
            "link":       link,
        }

    except Exception as e:
        print(f"   ⚠️  Skipped a card: {e}")
        return None


def safe_get_text(parent, by, selector):
    try:
        return parent.find_element(by, selector).text.strip()
    except NoSuchElementException:
        return "N/A"