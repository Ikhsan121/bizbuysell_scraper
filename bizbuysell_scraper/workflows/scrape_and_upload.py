from patchright.async_api import async_playwright
from ..scraper.listing_scraper import scrape_container_links
from ..scraper.detail_scraper import fetch_detail_page
from ..integrations.airtable import airtable_push
from ..scraper.proxy import get_proxy_config_brightdata, get_proxy_config_dataimpulse
import random
import asyncio
import os

# Get absolute path to the chrome_profiles/profile_1 directory
BASE_DIR = os.path.dirname(os.path.dirname(__file__))  # goes up from workflows/
PROFILE_PATH = os.path.join(BASE_DIR, "chrome_profiles", "profile_1")



async def block_resources(route, request):
    if request.resource_type in ["image", "media", "font", "stylesheet"]:
        await route.abort()
    else:
        await route.continue_()


async def run_scraper():
    """
    Main orchestrator:
    1. Open browser (Playwright)
    2. Retrieve list of links
    3. Scrape details from each link
    4. Push directly to Airtable
    """
    proxy = get_proxy_config_dataimpulse()

    async with async_playwright() as p:
        browser = await p.chromium.launch_persistent_context(
            headless=False,
            proxy=proxy,
            user_data_dir=PROFILE_PATH,
            no_viewport=True,
            channel="chrome",
        )
        page = await browser.new_page()

        print("🚀 Starting scraper...")

        # Step 1: take the first 5 pages
        links = await scrape_container_links(page=page, start_page=1, end_page=5)
        print(f"🔗 Total links collected: {len(links)}")
        print(links)

        # Step 2 & 3: scrape the details of each link and push them directly to Airtable
        success_count = 0
        for link in links:
            data = await fetch_detail_page(page=page, url=link)
            if data:
                await airtable_push([data])  # push
                success_count += 1
                print(f"✅ Pushed record {success_count}: {link}")
            # # random delay between 2–5 seconds
            delay = random.uniform(2, 5)
            print(f"⏳ Sleeping {delay:.2f}s before next request...")
            await asyncio.sleep(delay)
        await browser.close()
        print(f"🏁 Scraper finished. Total records pushed: {success_count}")
