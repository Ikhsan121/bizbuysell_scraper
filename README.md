# BizBuySell Scraper

An **asynchronous Python scraper** for [BizBuySell](https://www.bizbuysell.com/) that collects business listings, extracts detailed information, and uploads them to **Airtable**.  
The project is designed to be **modular, scalable, and easy to extend** (e.g., switching proxies, adding new integrations, handling price updates).

---

## 🚀 Features

* Scrapes the **first 5 pages** of BizBuySell business listings.  
* Collects detailed information from each listing (title, location, asking price, broker details, etc.).  
* **Asynchronous scraping** with Playwright + BeautifulSoup.  
* Randomized request intervals to avoid bot detection.  
* Airtable integration with **advanced upsert** logic:
  * If both **Link** and **EBITDA** match → record is updated.
  * If **Link** is the same but **EBITDA** differs → new record is created (to track price or performance changes).  
* Optional **DataImpulse residential proxy** support (replaces Bright Data).  
* Playwright optimized to skip unnecessary media (faster scraping).  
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
│   │   └── proxy.py              # Proxy manager (supports DataImpulse)
│   ├── integrations/
│   │   └── airtable.py           # Airtable integration (upsert by Link + EBITDA)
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
USE_DATAIMPULSE=true
DATAIMPULSE_HOST=gw.dataimpulse.com
DATAIMPULSE_PORT=8000
DATAIMPULSE_USER=your_dataimpulse_username
DATAIMPULSE_PASS=your_dataimpulse_password
```

If you don’t want to use a proxy, set:
```env
USE_DATAIMPULSE=false
```

---

## ▶️ Running the Scraper

Once everything is set up:

```bash
python run.py
```

This will:

1. Launch the Playwright browser (with DataImpulse proxy if enabled).  
2. Scrape listing URLs (first 5 pages by default).  
3. Extract detailed info for each listing.  
4. Push or update records in Airtable — adding new rows if the same listing appears with different EBITDA (e.g., price changes).

---

## 🧪 Testing

Unit tests are stored under `tests/`. Run with:

```bash
pytest
```

---

## 📌 Notes

* Default scraping goes through the first **5 pages** (adjust in `config.py`).  
* Randomized delays are included to minimize bot detection.  
* Airtable integration checks for duplicates using **both `Link` and `EBITDA`** fields.  
* The scraper blocks image, video, and stylesheet requests to **speed up loading**.  
* Fully modular design — easily extendable for other data sources or database backends.

---

## 📜 License

MIT License © 2025
