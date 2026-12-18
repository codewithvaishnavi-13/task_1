"""
Web Scraping & Dataset Creation Project
Demo target: https://books.toscrape.com/ (a website made for scraping practice)

Outputs:
  data/books_dataset.csv
  data/books_dataset.xlsx

Usage:
  python scraper.py
  python scraper.py --pages 3
  python scraper.py --pages all
"""

import argparse
import time
from pathlib import Path
from urllib.parse import urljoin

import pandas as pd
import requests
from bs4 import BeautifulSoup

BASE_URL = "https://books.toscrape.com/"
OUTPUT_DIR = Path("data")
HEADERS = {
    "User-Agent": "LearningWebScraper/1.0 (educational project)"
}


def get_soup(url: str, session: requests.Session) -> BeautifulSoup:
    """Download one page and parse its HTML."""
    response = session.get(url, headers=HEADERS, timeout=20)
    response.raise_for_status()
    return BeautifulSoup(response.text, "html.parser")


def parse_books(soup: BeautifulSoup, page_url: str) -> list[dict]:
    """Extract book details from one catalogue page."""
    records = []

    for book in soup.select("article.product_pod"):
        title_link = book.select_one("h3 a")
        price_tag = book.select_one(".price_color")
        availability_tag = book.select_one(".availability")
        rating_classes = book.select_one("p.star-rating")

        title = title_link.get("title", "").strip() if title_link else ""
        detail_url = urljoin(page_url, title_link.get("href", "")) if title_link else ""
        price_text = price_tag.get_text(strip=True) if price_tag else ""
        # The demo website displays prices in pounds.
        price = float(price_text.replace("£", "").replace("Â", "")) if price_text else None
        availability = " ".join(availability_tag.stripped_strings) if availability_tag else ""
        rating = ""
        if rating_classes:
            classes = rating_classes.get("class", [])
            rating = next((item for item in classes if item != "star-rating"), "")

        records.append({
            "title": title,
            "price_gbp": price,
            "rating": rating,
            "availability": availability,
            "detail_url": detail_url,
        })

    return records


def scrape(pages: int | None) -> pd.DataFrame:
    """Scrape a chosen number of pages; None means follow all catalogue pages."""
    all_records = []
    next_url = BASE_URL
    page_number = 0

    with requests.Session() as session:
        while next_url and (pages is None or page_number < pages):
            page_number += 1
            print(f"Scraping page {page_number}: {next_url}")

            soup = get_soup(next_url, session)
            all_records.extend(parse_books(soup, next_url))

            next_link = soup.select_one("li.next a")
            next_url = urljoin(next_url, next_link["href"]) if next_link else None

            # Be considerate to the demo website.
            if next_url:
                time.sleep(1)

    return pd.DataFrame(all_records)


def main():
    parser = argparse.ArgumentParser(description="Create a books dataset from Books to Scrape.")
    parser.add_argument(
        "--pages",
        default="all",
        help="Number of pages to scrape, or 'all' (default: all).",
    )
    args = parser.parse_args()

    if args.pages.lower() == "all":
        page_limit = None
    else:
        try:
            page_limit = int(args.pages)
            if page_limit < 1:
                raise ValueError
        except ValueError:
            parser.error("--pages must be a positive integer or 'all'.")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    try:
        df = scrape(page_limit)
    except requests.RequestException as exc:
        raise SystemExit(f"Network/request error: {exc}")

    if df.empty:
        raise SystemExit("No records were collected. Check the website or your internet connection.")

    csv_path = OUTPUT_DIR / "books_dataset.csv"
    xlsx_path = OUTPUT_DIR / "books_dataset.xlsx"

    df.to_csv(csv_path, index=False, encoding="utf-8-sig")
    try:
        df.to_excel(xlsx_path, index=False)
    except ImportError:
        print("Excel export skipped. Install openpyxl with: pip install openpyxl")

    print("\nScraping completed!")
    print(f"Books collected: {len(df)}")
    print(f"CSV saved to: {csv_path.resolve()}")
    if xlsx_path.exists():
        print(f"Excel saved to: {xlsx_path.resolve()}")
    print("\nDataset preview:")
    print(df.head(10).to_string(index=False))


if __name__ == "__main__":
    main()
