import urllib.request
from bs4 import BeautifulSoup as soup
import json
import re

bills = [
    'SB 2',
    "SB 12",
    'SB 13',
    'SB 26',
    'SB 1565',
    'SB 686',
    'SB 371',
    'SB 204',
    'SB 609',
    'SB 112',
    'SB 400',
    'SB 813',
    'HB 3',
    'HB 294',
    'HB 2',
]

senate_floor_main_page = 'https://capitol.texas.gov/Calendars/CalendarsByLegislature.aspx?Chbr=S&ForLeg=1'

def make_soup(url):
    try:
        page = urllib.request.urlopen(url)
        data = soup(page, 'lxml')
        return data
    except urllib.error.URLError as e:
        print(f"Error opening URL: {e}")
        return None

list_floor_goings_on = []
bill_data_by_date = {}  # Store data with date as key
bill_data_by_bill = {}  # Store data with bill as key

floor_stuff = make_soup(senate_floor_main_page)

if floor_stuff:
    for things in floor_stuff.find_all('a'):
        href = things.get('href')

        if href is None:
            continue
        elif 'https' in href:
            continue
        elif '.htm' in href:
            full_url = 'https://capitol.texas.gov' + href
            floor_meetings = make_soup(full_url)

            if floor_meetings:
                # Extract the date
                date_elements = floor_meetings.find_all('p', style='text-align:center;')
                date_text = None
                for dates in date_elements:
                    span = dates.find('span', style='font-weight:bold;text-decoration:none;')
                    if span:
                        date_match = re.match(r"^[A-Za-z]+\s+\d{1,2},\s+\d{4}$", span.text)
                        if date_match:
                            date_text = span.text
                            break

                # Extract the notice of intent (action)
                notice_text = None
                notice_elements = floor_meetings.find_all('p', style='text-align:center;')
                for notice in notice_elements:
                    span = notice.find('span', style='font-weight:bold;text-decoration:underline;')
                    if span:
                        notice_text = span.text
                        break

                for floor_bills in floor_meetings.find_all('a'):
                    for target_bills in bills:
                        pattern = r'\b' + re.escape(target_bills) + r'\b'
                        if re.search(pattern, floor_bills.text):
                            print(f"Bill: {target_bills}, Date: {date_text}, Notice: {notice_text}")

                            if date_text and notice_text:  # Only store if both date and notice are found
                                # Store data with date as key
                                if date_text not in bill_data_by_date:
                                    bill_data_by_date[date_text] = {}
                                bill_data_by_date[date_text][target_bills] = notice_text

                                # Store data with bill as key
                                if target_bills not in bill_data_by_bill:
                                    bill_data_by_bill[target_bills] = []
                                bill_data_by_bill[target_bills].append({"date": date_text, "action": notice_text})

    # Save to JSON files
    with open('bill_tracking_by_date.json', 'w') as f:
        json.dump(bill_data_by_date, f, indent=4)

    with open('bill_tracking_by_bill.json', 'w') as f:
        json.dump(bill_data_by_bill, f, indent=4)

else:
    print("Could not retrieve the main senate floor page.")



bills = [
    'SB 2',
    "SB 12",
    'SB 13',
    'SB 26',
    'SB 1565',
    'SB 686',
    'SB 371',
    'SB 204',
    'SB 609',
    'SB 112',
    'SB 400',
    'SB 813',
    'HB 3',
    'HB 294',
    'HB 2',
]

senate_floor_main_page = 'https://capitol.texas.gov/Calendars/CalendarsByLegislature.aspx?Chbr=H&ForLeg=1'

def make_soup(url):
    try:
        page = urllib.request.urlopen(url)
        data = soup(page, 'lxml')
        return data
    except urllib.error.URLError as e:
        print(f"Error opening URL: {e}")
        return None

list_floor_goings_on = []
bill_data_by_date = {}  # Store data with date as key
bill_data_by_bill = {}  # Store data with bill as key

floor_stuff = make_soup(senate_floor_main_page)

if floor_stuff:
    for things in floor_stuff.find_all('a'):
        href = things.get('href')

        if href is None:
            continue
        elif 'https' in href:
            continue
        elif '.htm' in href:
            full_url = 'https://capitol.texas.gov' + href
            floor_meetings = make_soup(full_url)

            if floor_meetings:
                # Extract the date
                date_elements = floor_meetings.find_all('p', style='text-align:center;')
                date_text = None
                for dates in date_elements:
                    span = dates.find('span', style='font-weight:bold;text-decoration:none;')
                    if span:
                        date_match = re.match(r"^[A-Za-z]+\s+\d{1,2},\s+\d{4}$", span.text)
                        if date_match:
                            date_text = span.text
                            break

                # Extract the notice of intent (action)
                notice_text = None
                notice_elements = floor_meetings.find_all('p', style='text-align:center;')
                for notice in notice_elements:
                    span = notice.find('span', style='font-weight:bold;text-decoration:underline;')
                    if span:
                        notice_text = span.text
                        break

                for floor_bills in floor_meetings.find_all('a'):
                    for target_bills in bills:
                        pattern = r'\b' + re.escape(target_bills) + r'\b'
                        if re.search(pattern, floor_bills.text):
                            print(f"Bill: {target_bills}, Date: {date_text}, Notice: {notice_text}")

                            if date_text and notice_text:  # Only store if both date and notice are found
                                # Store data with date as key
                                if date_text not in bill_data_by_date:
                                    bill_data_by_date[date_text] = {}
                                bill_data_by_date[date_text][target_bills] = notice_text

                                # Store data with bill as key
                                if target_bills not in bill_data_by_bill:
                                    bill_data_by_bill[target_bills] = []
                                bill_data_by_bill[target_bills].append({"date": date_text, "action": notice_text})

    # Save to JSON files
    with open('house_bill_tracking_by_date.json', 'w') as f:
        json.dump(bill_data_by_date, f, indent=4)

    with open('house_bill_tracking_by_bill.json', 'w') as f:
        json.dump(bill_data_by_bill, f, indent=4)

else:
    print("Could not retrieve the main senate floor page.")