import asyncio
import re
from bs4 import BeautifulSoup
from datetime import datetime
from ..config import CONCURRENCY_LIMIT

semaphore = asyncio.Semaphore(CONCURRENCY_LIMIT)

async def fetch_detail_page(context, url):
    """
    Get details from each ad (async).
    """
    async with semaphore:
        try:
            page = await context.new_page()
            webdriver_status = await page.evaluate("navigator.webdriver")
            print("webdriver status from details: ", webdriver_status)
            await page.goto(url,wait_until="domcontentloaded", timeout=30000)
            await page.wait_for_selector('h1.bfsTitle', timeout=30000)
            html = await page.content()
            await page.close()

            soup = BeautifulSoup(html, "html.parser")
            # Extract details
            data_dict = {}
            title_element = soup.find('h1', class_='bfsTitle')
            data_dict['Title'] = title_element.text.strip() if title_element else None

            location_element = soup.find('span', class_='f-l cs-800 flex-center g8 opacity-70')
            data_dict['Location'] = location_element.text.strip() if location_element else None

            asking_price_element = soup.find('span', string='Asking Price:')
            data_dict['Asking Price'] = asking_price_element.find_next_sibling(
                'span').text.strip() if asking_price_element else None

            cash_flow_element = soup.find('span', string='Cash Flow (SDE):')
            data_dict['Cash Flow'] = cash_flow_element.find_next_sibling(
                'span').text.strip() if cash_flow_element else None

            business_description_element = soup.find('div', class_='businessDescription')
            data_dict['Description'] = business_description_element.text.replace("\n",
                                                                                 " ").strip() if business_description_element else None

            broker_name_element = soup.find('a', class_='broker-name')
            data_dict['Broker Name'] = broker_name_element.text.strip() if broker_name_element else None

            broker_phone_number_element = soup.find('span', class_="ctc_phone")
            data_dict['Phone Number'] = broker_phone_number_element.find('a').get('href').replace("tel:",
                                                                                                  "").strip() if broker_phone_number_element else None

            gross_revenue_element = soup.find('span', string='Gross Revenue:')
            data_dict['Gross Revenue'] = gross_revenue_element.find_next_sibling(
                'span').text.strip() if gross_revenue_element else None

            ebitda_element = soup.find('span', string='EBITDA:')
            data_dict['EBITDA'] = ebitda_element.find_next_sibling(
                'span').text.strip() if ebitda_element else None

            ffe_element = soup.find('dt', string='Furniture, Fixtures, & Equipment (FF&E):')
            data_dict['Furniture, Fixtures, & Equipment (FF&E)'] = re.sub(r"[^\d$]", "",
                                                                          ffe_element.find_next_sibling('dd').get_text(
                                                                              strip=True)) \
                if ffe_element else None

            inventory_element = soup.find('dt', string='Inventory:')
            data_dict['Inventory'] = re.sub(r"[^\d$]", "",
                                            inventory_element.find_next_sibling("dd").get_text(strip=True)) \
                if inventory_element else None

            established_element = soup.find('span', string='Established:')
            data_dict['Established'] = established_element.find_next_sibling(
                'span').text.strip() if established_element else None

            rent_element = soup.find('span', string='Rent:')
            data_dict['Rent'] = rent_element.find_next_sibling(
                'span').text.strip() if rent_element else None

            employees_element = soup.find('span', attrs={"class": "normal"}, string='Employees:')
            data_dict['Employees'] = employees_element.find_parent('dt').find_next_sibling('dd').text.strip() \
                if employees_element else None

            facilities_element = soup.find('span', attrs={"class": "normal"}, string='Facilities:')
            data_dict['Facilities'] = facilities_element.find_parent('dt').find_next_sibling('dd').text.strip() \
                if facilities_element else None

            competition_element = soup.find('span', attrs={"class": "normal"}, string='Competition:')
            data_dict['Competition'] = competition_element.find_parent('dt').find_next_sibling('dd').text.strip() \
                if competition_element else None

            growth_expansion_element = soup.find('span', attrs={"class": "normal"}, string='Growth & Expansion:')
            data_dict['Growth & Expansion'] = growth_expansion_element.find_parent('dt').find_next_sibling(
                'dd').text.strip().replace("\n", " ") \
                if growth_expansion_element else None

            financing_element = soup.find('span', attrs={"class": "normal"}, string='Financing:')
            data_dict['Financing'] = financing_element.find_parent('dt').find_next_sibling(
                'dd').text.strip() \
                if financing_element else None

            support_element = soup.find('span', attrs={"class": "normal"}, string='Support & Training:')
            data_dict['Support & Training'] = support_element.find_parent('dt').find_next_sibling(
                'dd').text.strip() \
                if support_element else None

            reason_element = soup.find('span', attrs={"class": "normal"}, string='Reason for Selling:')
            data_dict['Reason for Selling'] = reason_element.find_parent('dt').find_next_sibling(
                'dd').text.strip() \
                if reason_element else None

            home_element = soup.find('span', attrs={"class": "normal"}, string='Home-Based:')
            data_dict['Home-Based'] = home_element.find_parent('dt').find_next_sibling(
                'dd').text.strip() \
                if home_element else None

            building_element = soup.find('span', attrs={"class": "normal"}, string='Building SF:')
            data_dict['Building SF'] = building_element.find_parent('dt').find_next_sibling(
                'dd').text.strip() \
                if building_element else None

            real_estate_element = soup.find('span', attrs={"class": "normal"}, string='Real Estate:')
            data_dict['Real Estate'] = real_estate_element.find_parent('dt').find_next_sibling(
                'dd').text.strip() \
                if real_estate_element else None

            lease_element = soup.find('span', attrs={"class": "normal"}, string='Lease Expiration:')
            data_dict['Lease Expiration'] = lease_element.find_parent('dt').find_next_sibling(
                'dd').text.strip() \
                if lease_element else None

            data_dict["Time Added"] = datetime.now().strftime('%Y-%m-%d')

            data_dict["Link"] = url

            return data_dict


        except Exception as e:
            print(f"[ERROR] Failed to scrape {url}: {e}")
            try:
                await page.close()
            except:
                pass
            return None
