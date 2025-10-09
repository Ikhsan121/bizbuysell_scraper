from playwright.async_api import async_playwright
from ..scraper.listing_scraper import scrape_container_links
from ..scraper.detail_scraper import fetch_detail_page
from ..integrations.airtable import airtable_push
from ..scraper.proxy import get_proxy_config_brightdata, get_proxy_config_dataimpulse
import random
import asyncio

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

        browser = await p.firefox.launch(
            headless=True,
            proxy=proxy)
        context = await browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:127.0) Gecko/20100101 Firefox/127.0",
            ignore_https_errors=True
        )

        # Block image, video, stylesheet requests
        await context.route("**/*", lambda route: asyncio.create_task(
            route.abort() if route.request.resource_type in ["image", "media", "font",
                                                             "stylesheet"] else route.continue_()
        ))


        print("🚀 Starting scraper...")

        # Step 1: take the first 5 pages
        links = await scrape_container_links(context, start_page=1, end_page=5)
        print(f"🔗 Total links collected: {len(links)}")

        # Step 2 & 3: scrape the details of each link and push them directly to Airtable
        success_count = 0
        for link in links:
            data = await fetch_detail_page(context, link)
            if data:
                await airtable_push([data])  # push
                success_count += 1
                print(f"✅ Pushed record {success_count}: {link}")
            # random delay between 4–9 seconds
            delay = random.uniform(4, 9)
            print(f"⏳ Sleeping {delay:.2f}s before next request...")
            await asyncio.sleep(delay)
        await browser.close()
        print(f"🏁 Scraper finished. Total records pushed: {success_count}")
