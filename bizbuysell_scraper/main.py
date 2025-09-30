import asyncio
from .workflows.scrape_and_upload import run_scraper

if __name__ == "__main__":
    asyncio.run(run_scraper())
