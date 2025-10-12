import asyncio
import random
from aiolimiter import AsyncLimiter
from ..config import  REQUESTS_PER_SECOND

limiter = AsyncLimiter(REQUESTS_PER_SECOND, 1)

async def scrape_container_links(context, start_page, end_page):
    """
    Ambil semua URL iklan dari halaman listing.
    """
    ads_links = []
    for page_num in range(start_page, end_page + 1):
        list_url = f"https://www.bizbuysell.com/businesses-for-sale/{page_num}/?q=Y2Zmcm9tPTIwMDAwMCZsdD0zMCw0MCw4MA%3D%3D"
        print(f"🔍 Scraping page {page_num}: {list_url}")

        page = await context.new_page()
        webdriver_status = await page.evaluate("navigator.webdriver")
        print("webdriver status from listing: ", webdriver_status)
        async with limiter:  # rate limit
            await page.goto(list_url,wait_until="domcontentloaded",  timeout=30000)
            showcase_links = [await el.get_attribute("href") for el in await page.locator("a.showcase").element_handles()]
            diamond_links = [await el.get_attribute("href") for el in await page.locator("a.diamond").element_handles()]
            basic_links = [await el.get_attribute("href") for el in await page.locator("a.basic").element_handles()]

            links = (showcase_links or []) + (diamond_links or []) + (basic_links or [])
            links = [link for link in links if link and link.startswith(("http://", "https://"))]
            ads_links.extend(links)

        print(f"✅ Page {page_num} got {len(links)} links (total {len(ads_links)})")
        await asyncio.sleep(random.uniform(2, 5))
        await page.close()

    return ads_links
