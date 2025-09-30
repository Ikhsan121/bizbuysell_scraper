# BizBuySell Scraper

An **asynchronous Python scraper** for [BizBuySell](https://www.bizbuysell.com/) that collects business listings, extracts detailed information, and uploads them to **Airtable**.
The project is designed to be **modular, scalable, and easy to extend** (e.g., switching proxies, adding new integrations).

---

## 🚀 Features

* Scrapes the **first 5 pages** of BizBuySell business listings.
* Collects detailed information from each listing (title, location, asking price, broker details, etc.).
* **Asynchronous scraping** with Playwright + BeautifulSoup.
* Randomized request intervals to avoid bot detection.
* Airtable integration with **upsert** logic (update if record exists, insert otherwise).
* Optional **Bright Data residential proxy** support.
* Configurable via `.env` file.

---

## 📂 Project Structure

```
bizbuysell_scraper/
│── bizbuysell_scraper/
│   ├── config.py                 # Configuration & environment variables
│   ├── main.py                   # Entry point
│   ├── scraper/
│   │   ├── listing_scraper.py    # Collects listing URLs
│   │   ├── detail_scraper.py     # Scrapes details from each listing
│   │   └── proxy.py              # (Optional) proxy manager
│   ├── integrations/
│   │   └── airtable.py           # Airtable integration
│   └── workflows/
│       └── scrape_and_upload.py  # Orchestration: scrape → parse → upload
│
├── tests/                        # Unit tests
├── .env.example                  # Example environment file (copy to .env)
├── requirements.txt              # Dependencies
├── README.md
└── run.py                        # Simple runner
```

---

## ⚙️ Installation (after extracting ZIP)

1. **Extract the ZIP file** to any folder (e.g., `Documents/bizbuysell_scraper`).

2. **Open a terminal in that folder** (or PyCharm terminal).

3. **Set up a virtual environment**:

   ```bash
   python -m venv venv
   # Activate it
   venv\Scripts\activate      # On Windows
   source venv/bin/activate   # On Mac/Linux
   ```

4. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

5. **Install Playwright browsers**:

   ```bash
   playwright install
   ```

---

## 🔑 Environment Variables

Copy `.env.example` into `.env` and fill in your own credentials:

```env
# Airtable
AIRTABLE_BASE_ID=appXXXXXXXX
AIRTABLE_API_KEY=patXXXXXXXX
AIRTABLE_TABLE_NAME=bizbuysell

# Proxy (optional)
USE_BRIGHTDATA=true
BRIGHTDATA_HOST=brd.superproxy.io
BRIGHTDATA_PORT=33335
BRIGHTDATA_USER=brd-customer
BRIGHTDATA_PASS=bmmxxxxxxx
```

If you don’t want to use a proxy, set:

```env
USE_BRIGHTDATA=false
```

---

## ▶️ Running the Scraper

Once everything is set up:

```bash
python run.py
```

This will:

1. Launch Playwright browser.
2. Scrape listing URLs (first 5 pages).
3. Extract details for each listing.
4. Push results to Airtable.

---

## 🧪 Testing

Unit tests are stored under `tests/`. Run with:

```bash
pytest
```

---

## 📌 Notes

* Default scraping goes through the first **5 pages** only (adjust in `config.py` if needed).
* Randomized delays are included to reduce the chance of being detected as a bot.
* Airtable integration uses the `Link` field to check for duplicates before inserting.
* Project is modular: you can extend it to other sources or databases.

---

## 📜 License

MIT License © 2025
