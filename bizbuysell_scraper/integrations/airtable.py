import asyncio
import aiohttp
from ..config import AIRTABLE_API_URL, HEADERS

# Rate limiter Airtable (5 request/s recommended)
RATE_LIMIT = asyncio.Semaphore(5)

async def upsert_record(session, record):
    """
    Upsert (update/insert) 1 record to Airtable based on field 'Link'.
    """
    link = str(record.get("Link"))
    ebitda = str(record.get("EBITDA", ""))  # safely handle missing EBITDA

    async with RATE_LIMIT:
        # check whether the data already exists based on Link AND EBITDA
        params = {
            "filterByFormula": f"AND({{Link}} = '{link}', {{EBITDA}} = '{ebitda}')"
        }
        async with session.get(AIRTABLE_API_URL, headers=HEADERS, params=params) as resp:
            data = await resp.json()

        if data.get("records"):
            # update
            record_id = data["records"][0]["id"]
            update_url = f"{AIRTABLE_API_URL}/{record_id}"
            async with session.patch(update_url, headers=HEADERS, json={"fields": record}) as resp:
                await resp.text()
            print(f"🔄 Updated {link} (EBITDA={ebitda})")
        else:
            # insert
            async with session.post(AIRTABLE_API_URL, headers=HEADERS, json={"fields": record}) as resp:
                await resp.text()
            print(f"✅ Created new record: {link} (EBITDA={ebitda})")

async def airtable_push(records):
    """
    Upload list of records (list of dict) to Airtable.
    """
    async with aiohttp.ClientSession() as session:
        tasks = [upsert_record(session, r) for r in records]
        await asyncio.gather(*tasks)
        print(f"📤 Uploaded {len(records)} record(s) to Airtable")
