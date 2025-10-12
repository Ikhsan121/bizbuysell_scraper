from playwright.async_api import async_playwright
from ..scraper.listing_scraper import scrape_container_links
from ..scraper.detail_scraper import fetch_detail_page
from ..integrations.airtable import airtable_push
from ..scraper.proxy import get_proxy_config_brightdata, get_proxy_config_dataimpulse
import random
import asyncio
from playwright_stealth import Stealth
from camoufox.async_api import AsyncCamoufox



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

    async with AsyncCamoufox(
            headless=False,
            proxy=proxy,
            geoip=True,
            humanize=True
    ) as browser:

        context= await browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36"
        )

        print("🚀 Starting scraper...")

        # # Step 1: take the first 5 pages
        # links = await scrape_container_links(context, start_page=1, end_page=1)
        # print(f"🔗 Total links collected: {len(links)}")
        # print(links)

        # Step 2 & 3: scrape the details of each link and push them directly to Airtable
        success_count = 0
        links = ['https://www.bizbuysell.com/business-opportunity/top-business-brokerage-manda-firm-key-la-territory-and-active-pipeline/2400110/', 'https://www.bizbuysell.com/business-opportunity/papajohns-largest-pizza-chain-in-brighton-co-for-sale/2393758/', 'https://www.bizbuysell.com/business-opportunity/amazon-linehaul-and-brokers-freight-passive-trucking-investment/2367680/', 'https://www.bizbuysell.com/business-opportunity/home-improvement-siding-business-in-oklahoma-city/2367468/', 'https://www.bizbuysell.com/business-auction/high-visibility-value-add-retail-center/36811733/', 'https://www.bizbuysell.com/business-auction/high-visibility-value-add-retail-center/36811733/', 'https://www.bizbuysell.com/business-auction/high-visibility-value-add-retail-center/36811733/', 'https://www.bizbuysell.com/business-opportunity/profitable-skin-care-wholesale-distribution/2239085/', 'https://www.bizbuysell.com/business-opportunity/ski-resort-transportation-services-steamboat-springs-colorado/1854491/', 'https://www.bizbuysell.com/business-opportunity/prominent-e-com-boutique-2-2m-revenue-225k-customers/2423960/', 'https://www.bizbuysell.com/business-opportunity/landscaping-co-60k-in-monthly-recurring-revenue-no-exp-needed/2423557/', 'https://www.bizbuysell.com/business-opportunity/thriving-3pl-and-ecommerce-fulfillment-business-480k-net-income/2422996/', 'https://www.bizbuysell.com/business-opportunity/b2b-distributor-of-commercial-products-lighting-safety-equipment-and/2422470/', 'https://www.bizbuysell.com/business-opportunity/14-unit-qsr-acquistion-opportunity-with-1-53m-ebitda/2412650/', 'https://www.bizbuysell.com/business-opportunity/mexican-restaurant-and-bar-high-gross-high-net-100-employee-run/2412317/', 'https://www.bizbuysell.com/business-opportunity/premium-artisanal-dessert-brand-with-e-commerce-and-nationwide-poten/2412210/', 'https://www.bizbuysell.com/business-opportunity/circle-k-franchise-real-estate-land-and-building-beer-and-wine-lis/2411301/', 'https://www.bizbuysell.com/business-opportunity/auto-body-repair-shop-low-rent-high-net-san-fernando-valley/2409258/', 'https://www.bizbuysell.com/business-opportunity/general-contracting-business-highly-reputable-and-profitable-in-maine/2404726/', 'https://www.bizbuysell.com/business-opportunity/high-margin-beverage-brand-national-retail-presence-10-mm-potential/2400517/', 'https://www.bizbuysell.com/business-opportunity/4-unit-health-focused-franchise-only-65k-net-out-of-pocket/2400504/', 'https://www.bizbuysell.com/business-opportunity/auto-group-including-japanese-brand-inventory-included/2399750/', 'https://www.bizbuysell.com/business-opportunity/van-cargo-freight-non-cdl-logistics-business-hot-shot-transportation/2395046/', 'https://www.bizbuysell.com/business-opportunity/thriving-medical-spa-in-the-philadelphia-suburbs-w-equipment/2393746/', 'https://www.bizbuysell.com/business-opportunity/successful-halloween-haunted-attraction-dramatic-price-reduction/2367018/', 'https://www.bizbuysell.com/business-opportunity/home-improvement-siding-business-in-delaware-de/2366745/', 'https://www.bizbuysell.com/business-opportunity/well-known-established-profitable/2331905/', 'https://www.bizbuysell.com/business-opportunity/high-profile-restaurant-located-in-a-historic-building/2330157/', 'https://www.bizbuysell.com/business-opportunity/well-established-car-hauling-company/2271882/', 'https://www.bizbuysell.com/business-opportunity/transportation-business-for-sale-biz-land/2270380/', 'https://www.bizbuysell.com/business-opportunity/new-price-1-9m-for-mfg-op-w-1-4m-400k-sde-w-500k-re-and-100k-inv/2267955/', 'https://www.bizbuysell.com/business-opportunity/highly-profitable-general-contractor/2256269/', 'https://www.bizbuysell.com/business-opportunity/profitable-restaurant-in-prime-location-with-great-dining-experience/2244018/', 'https://www.bizbuysell.com/business-opportunity/500k-annual-net-income-4-truck-car-hauler-fleet-secure-investment/2105966/', 'https://www.bizbuysell.com/business-opportunity/thriving-b2b-marketing-agency/2423680/', 'https://www.bizbuysell.com/business-opportunity/dumpster-rental-e-commerce-asset-light-60-markets-1-13m-sde/2423533/', 'https://www.bizbuysell.com/business-opportunity/retail-sporting-goods-store-south-western-ontario/2420956/', 'https://www.bizbuysell.com/business-opportunity/profitable-auto-glass-shop-40-years-of-steady-cash-flow/2405059/', 'https://www.bizbuysell.com/business-opportunity/aca-health-insurance-agency-800-clients-20k-month-in-revenue/2400228/', 'https://www.bizbuysell.com/business-opportunity/hardware-store-and-lumber-yard-a-turn-key-operation/2366521/', 'https://www.bizbuysell.com/business-opportunity/full-service-e-commerce-prep-center-3pl-8-years-in-business/2366258/', 'https://www.bizbuysell.com/business-opportunity/10-fedex-pandd-routes-for-sale-syracuse-ny/2342140/', 'https://www.bizbuysell.com/business-opportunity/well-established-masonry-and-concrete-company-for-sale-in-long-island-ny/2331625/', 'https://www.bizbuysell.com/business-opportunity/established-tree-service-and-landscaping-company-with-growth-potential/2330768/', 'https://www.bizbuysell.com/business-opportunity/19-fedex-pandd-routes-eastern-iowa/2319532/', 'https://www.bizbuysell.com/business-opportunity/highly-profitable-b2b-print-promo-and-marketing-business/2319062/', 'https://www.bizbuysell.com/business-opportunity/proven-office-supplies-fba-business-with-stable-revenue/2316210/', 'https://www.bizbuysell.com/business-opportunity/rare-opportunity-large-established-insurance-agency-for-sale/2422848/', 'https://www.bizbuysell.com/business-opportunity/profitable-construction-company-with-its-own-mobile-concrete-plant/2400165/', 'https://www.bizbuysell.com/business-opportunity/profitable-restaurant-fully-staffed-great-location/2388036/', 'https://www.bizbuysell.com/business-opportunity/high-traffic-leisure-retail-icon-semi-absentee-unbroker-exclusive/2387968/', 'https://www.bizbuysell.com/business-opportunity/car-subscription-and-used-auto-dealership/2387854/', 'https://www.bizbuysell.com/business-opportunity/high-end-commercial-and-residential-drywall-and-construction-company/2368307/']

        for link in links:
            data = await fetch_detail_page(context, link)
            if data:
                await airtable_push([data])  # push
                success_count += 1
                print(f"✅ Pushed record {success_count}: {link}")
            # # random delay between 1–5 seconds
            # delay = random.uniform(1, 5)
            # print(f"⏳ Sleeping {delay:.2f}s before next request...")
            # await asyncio.sleep(delay)
        await browser.close()
        print(f"🏁 Scraper finished. Total records pushed: {success_count}")
