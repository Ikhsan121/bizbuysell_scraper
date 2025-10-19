import os
from dotenv import load_dotenv

# load .env file
load_dotenv()

# Base URL BizBuySell
BASE_URL = "https://www.bizbuysell.com/businesses-for-sale/?q=ZGxhPTM%3D"

# Concurrency & rate limit
CONCURRENCY_LIMIT = 5
REQUESTS_PER_SECOND = 2

# Airtable config
AIRTABLE_BASE_ID = os.getenv("AIRTABLE_BASE_ID")
AIRTABLE_TABLE_NAME = os.getenv("AIRTABLE_TABLE_NAME", "bizbuysell")
AIRTABLE_API_KEY = os.getenv("AIRTABLE_API_KEY")
AIRTABLE_API_URL = f"https://api.airtable.com/v0/{AIRTABLE_BASE_ID}/{AIRTABLE_TABLE_NAME}"

# Headers for Airtable API
HEADERS = {
    "Authorization": f"Bearer {AIRTABLE_API_KEY}",
    "Content-Type": "application/json"
}

# Proxy toggle
USE_BRIGHTDATA = os.getenv("USE_BRIGHTDATA", "false").lower() == "true"
BRIGHTDATA_PROXY = os.getenv("BRIGHTDATA_PROXY")


# Pagination
START_PAGE=1
ENDPAGE=100
