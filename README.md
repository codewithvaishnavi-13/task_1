# Web Scraping & Dataset Creation

A beginner-friendly Python project that collects book information from **Books to Scrape**, a demo website built for scraping practice.

## Features
- Extracts book title, price, star rating, availability and detail-page URL.
- Follows pagination.
- Saves the result as CSV and Excel.
- Includes basic request timeout/error handling and a 1-second delay between pages.

## Requirements
- Python 3.10 or newer
- Internet connection

## Windows setup

Open Command Prompt in this project folder and run:

```bat
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Run the scraper

Scrape the first 3 pages (recommended for the first test):

```bat
python scraper.py --pages 3
```

Scrape all catalogue pages:

```bat
python scraper.py
```

## Output

The scraper creates a `data` folder containing:

- `books_dataset.csv` — suitable for Excel, Pandas and data analysis.
- `books_dataset.xlsx` — Excel workbook.

## Dataset columns

| Column | Description |
|---|---|
| title | Book title |
| price_gbp | Price in pounds sterling |
| rating | Star rating text (One to Five) |
| availability | Availability text shown on the listing |
| detail_url | Link to the book's detail page |

## Suggested analysis
- Average, minimum and maximum book price.
- Number of books in each rating category.
- Compare prices across rating categories.
- Create charts using Pandas and Matplotlib.

## Responsible use
This project intentionally uses https://books.toscrape.com/, a demo website for scraping practice. For other websites, check their terms, robots.txt, access restrictions and privacy requirements first. Do not bypass logins, paywalls, CAPTCHAs or technical protections. Keep request rates low.

## Troubleshooting
- `'python' is not recognized`: try `py scraper.py --pages 3`.
- `ModuleNotFoundError`: activate the virtual environment and run `pip install -r requirements.txt`.
- Network errors: check your internet connection and try again later.
