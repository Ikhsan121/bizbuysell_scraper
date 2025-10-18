from patchright.async_api import async_playwright
from ..scraper.listing_scraper import scrape_container_links
from ..scraper.detail_scraper import fetch_detail_page
from ..integrations.airtable import airtable_push
from ..scraper.proxy import get_proxy_config_brightdata, get_proxy_config_dataimpulse
from ..config import START_PAGE, ENDPAGE
import random
import asyncio
from datetime import datetime
import os
import asyncio
import shutil

# Get base path for profiles
BASE_DIR = os.path.dirname(os.path.dirname(__file__))  # goes up from workflows/
PROFILE_PATH = os.path.join(BASE_DIR, "chrome_profiles")

def create_new_profile_dir():
    """Create a new Chrome user profile folder (e.g., profile_20251014_1530)"""
    os.makedirs(PROFILE_PATH, exist_ok=True)
    new_name = f"profile_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    new_path = os.path.join(PROFILE_PATH, new_name)
    os.makedirs(new_path, exist_ok=True)
    return new_path


async def run_scraper():
    """
    Main orchestrator:
    - Open browser (Playwright)
    - Retrieve list of links
    - Scrape details from each link
    - Push directly to Airtable
    - Restart browser every 30 attempts (success or fail)
    """

    initial_page = START_PAGE
    final_page = ENDPAGE
    attempts_per_profile = 10  # after this, rotate profile

    total_attempts = 0
    profile_path = create_new_profile_dir()
    proxy = get_proxy_config_dataimpulse()

    async with async_playwright() as p:
        context = await p.chromium.launch_persistent_context(
            headless=False,
            proxy=proxy,
            user_data_dir=profile_path,
            no_viewport=True,
            channel="chrome",

        )
        page = await context.new_page()
        print(f"🚀 Started new browser session with profile: {profile_path}")

        for current_page in range(initial_page, final_page + 1):
            print(f"\n📄 Processing page {current_page}...\n")

            links = await scrape_container_links(page=page, start_page=current_page, end_page=current_page)
            print(f"🔗 Collected {len(links)} links on page {current_page}")

            for idx, link in enumerate(links, 1):
                total_attempts += 1

                try:
                    data = await fetch_detail_page(page=page, url=link)
                    if data:
                        await airtable_push([data])
                        print(f"✅ Pushed record {total_attempts}: {link}")
                    else:
                        print(f"⚠️ No data scraped for {link}")

                except Exception as e:
                    print(f"❌ Error on {link}: {e}")

                delay = random.uniform(1, 2)
                print(f"⏳ Sleeping {delay:.2f}s before next request...")
                await asyncio.sleep(delay)

                # Rotate browser and profile every 30 attempts
                if total_attempts % attempts_per_profile == 0:
                    print(f"\n♻️ Attempt #{total_attempts} reached — restarting browser with new profile...\n")
                    await context.close()

                    try:
                        shutil.rmtree(profile_path)
                        print(f"🧹 Removed old profile: {profile_path}")
                    except Exception as e:
                        print(f"⚠️ Failed to remove old profile: {e}")

                    # Start a new browser session
                    profile_path = create_new_profile_dir()
                    proxy = get_proxy_config_dataimpulse()
                    context = await p.chromium.launch_persistent_context(
                        headless=False,
                        proxy=proxy,
                        user_data_dir=profile_path,
                        no_viewport=True,
                        channel="chrome",
                    )
                    page = await context.new_page()
                    print(f"🆕 Started new browser session with profile: {profile_path}")

        await context.close()
        print("🏁 Scraper finished all pages.")

    # Final cleanup
    try:
        shutil.rmtree(profile_path)
        print(f"🧹 Cleaned up final profile: {profile_path}")
    except Exception as e:
        print(f"⚠️ Failed to delete final profile folder: {e}")