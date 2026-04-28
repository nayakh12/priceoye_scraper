# PriceOye Web Scraper (Python)

## Project Overview

This project is a web scraper built using Python to extract product data from **PriceOye.pk**. It collects product information such as title, category, price, and product URL across multiple categories and pages, and saves the structured data into a CSV file.

---

## Features

* Scrapes multiple product categories:

  * Laptops
  * Mobiles
  * Smartwatches
* Supports pagination (multiple pages per category)
* Extracts:

  * Product Title
  * Category
  * Price (cleaned and converted to integer)
  * Product URL
* Stores data in a structured CSV file

---

## Tech Stack

* Python 3
* Requests
* BeautifulSoup4
* Pandas

---

## Project Structure

```
priceoye_scraper/
│
├── scraper.py
├── products.csv
└── README.md
```

---

##  How It Works

1. Sends HTTP requests to PriceOye category pages
2. Parses HTML using BeautifulSoup
3. Finds product containers (`productBox`)
4. Extracts:

   * Product title
   * Price
   * Product link
5. Loops through:

   * Multiple categories
   * Multiple pages per category
6. Saves all data into a CSV file using Pandas

---

## Output Format

The final CSV file contains:

| category | title       | price  | url                                             |
| -------- | ----------- | ------ | ----------------------------------------------- |
| laptops  | Dell XPS 13 | 245000 | [https://priceoye.pk/](https://priceoye.pk/)... |

---

##  How to Run

```bash
pip install requests beautifulsoup4 pandas
python scraper.py
```

---

## Notes

* Website structure may change over time, which can break selectors.
* Some products may be skipped if HTML elements are missing.
* This project is for learning and educational purposes.

---

## What I Learned

* Web scraping fundamentals
* HTML structure analysis
* Handling pagination
* Data cleaning and transformation
* Building structured datasets from unstructured web data

---

## 👨‍💻 Author

Built as a learning project for Python web scraping and automation practice.
