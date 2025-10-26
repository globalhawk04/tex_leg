# i fucked around with that way to long but at least i learned something and it is about time i started using a paid version of sublime text

# this is a list of all the bills that were passed by the house and senate 
#https://capitol.texas.gov/Reports/Report.aspx?LegSess=75R&ID=passed

# the href ref lands to this: 
#https://capitol.texas.gov/BillLookup/History.aspx?LegSess=75R&Bill=HB1

# right now i only care about getting to this page 

# https://capitol.texas.gov/BillLookup/Text.aspx?LegSess=75R&Bill=HB1

#here i need two checks one to find the enrolled and the other to find the enrolled bill summary

# thing is though it seems like a waste of time because i can go direct to the page knowing that the url is based on the sesision and bill number.  when it 
# it changes i can just put a condition in the program to let me know where i left off.  if i space it out i wont overload the server
# a less hacky way would be to webscrape there which is honestly what i should do because it is good practice
# not every website is this predictable.  and if i run into a real jam i will go that direction but i seriously have a bunch of the code already
# this ended up working but the server did not like it so i ended up grabbing a list of hrefs from the main page
# then did the two step crawl from there
# sever seems to like that way more

import json
import pandas as pd 
import csv
import time
import pandas as pd
import json
import requests
import PyPDF2
import io
import urllib
import urllib.request
from bs4 import BeautifulSoup 
import selenium
from selenium import webdriver
from selenium.webdriver.chrome.service import Service 
from selenium.webdriver.common.by import By 
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC 

#experimenting here with opening from the last value in the previous list 

f = open('20_All__Texas_Bills.json')

data = json.load(f)

all_keys = []
create_json = []

for key in data:
	all_keys.append(key['bill_main_page'])
#this gives me the last element of the list
print(all_keys[-1])

house_urls_file = 'hb_sb_tex_bill_only.csv'
texas_urls = []

with open (house_urls_file,'r') as cfile:
	next(cfile)
	file_reader = csv.reader(cfile)
	for _list in file_reader:
		texas_urls.append(_list[1])
		#if '=HB' in _list[1]:
			#print(_list[1])
			#texas_urls.append(_list[1])
		#if '=SB' in _list[1]:
			#print(_list[1])
			#texas_urls.append(_list[1])

#pop out the index value from the list here
start_at = texas_urls.index(all_keys[-1])

#print(texas_urls[start_at])

#use index value to start at in the list and the -1 to indicate the last value of the list
#this is a way more pythonic way to start at a certian value in a list
#fucking love it


x = texas_urls[start_at:-1]
print(len(x))


#df = pd.DataFrame({'url':texas_urls})
#df.to_csv('hb_sb_tex_bill_only.csv') 

def make_soup(url):
	thepage = urllib.request.urlopen(url)
	soupdata = BeautifulSoup(thepage,'lxml')
	return soupdata

#using this range loop to keep the 

try:
	for _list_of_urls in texas_urls[start_at:-1]:
		print(_list_of_urls)
		soup = make_soup(_list_of_urls)
		for a in soup.findAll('a'):
			if a.get('href') is None:
				print('none')
			elif 'Text.aspx?' in a.get('href'):
				#print(a.get('href'))
				options = webdriver.ChromeOptions()
				options.add_argument('--ignore-certificate-errors')
				options.add_argument('--incognito')
				service = Service(executable_path='/bin/chromedriver')  # make sure this path is correct
				driver = webdriver.Chrome(service=service, options=options)
				driver.get('https://capitol.texas.gov/BillLookup/'+a.get('href'))
				time.sleep(.5)
				try:
					bill_summary_link = driver.find_element(By.ID, 'lnkBillSumm')
					#print(bill_summary_link)
				except Exception as e:
					#print('no bill summary link')
					bill_summary_link = ('no bill summary link')
					pass

				try:
					# Get the onclick attribute
					#get_attribute('onclick'): This is the method that gets the value of the 'onclick' attribute.
					onclick_attribute = bill_summary_link.get_attribute('onclick')
					# Extract the URL using string manipulation
					# while it looks like a tuple when returned it is not.  you could split and out the javascript and put the tuple in a list but then you 
					# have to figure out a way to get it out when it is just easier to isolote via regex splits
					#onclick_attribute.find("('") + 2 finds the starting position of the URL (after (').
					start_index = onclick_attribute.find("('") + 2
					#onclick_attribute.find("'", start_index) finds the ending position of the URL (before ')).
					end_index = onclick_attribute.find("'", start_index)
					#onclick_attribute[start_index:end_index] extracts the URL as a substring.
					bill_summary_url = onclick_attribute[start_index:end_index]
					#print('https://capitol.texas.gov/BillLookup/'+bill_summary_url)
					soup = make_soup('https://capitol.texas.gov/BillLookup/'+bill_summary_url)
					time.sleep(.5)
					sum_text_saved = []
					for bill_sum_text in soup.findAll():
						#print(bill_sum_text.text.strip())
						sum_text_saved.append(bill_sum_text.text.strip())
					sumt = ' '.join(sum_text_saved)
				except Exception as e:
					sumt = 'nothing here'
					bill_summary_url = ('no bill summary link')
					pass
				try:
					bill_enrolled_text_link = driver.find_elements(By.XPATH, '//a')
					#print(bill_enrolled_text_link)
					ent = []
					if bill_enrolled_text_link:
						for finding_link in bill_enrolled_text_link:
							#print(finding_link.get_attribute('href'))
							if finding_link.get_attribute('href') is None:
								pass
							elif 'F.htm' in finding_link.get_attribute('href'):
								#print(finding_link.get_attribute('href'))
								
								if 'billtext' in finding_link.get_attribute('href'):
									print(finding_link.get_attribute('href'))

									soup = make_soup(finding_link.get_attribute('href'))
									time.sleep(.5)
									enrolled_text_saved = []
									for bill_enrolled_text in soup.findAll():
										#print(bill_enrolled_text.text)
										enrolled_text_saved.append(bill_enrolled_text.text)
									ent= ' '.join(enrolled_text_saved)
				except Exception as e:
					pass
				try:										
					if bill_enrolled_text_link:
						for finding_link in bill_enrolled_text_link:
							#print(finding_link.get_attribute('href'))
							if finding_link.get_attribute('href') is None:
								pass
							elif 'I.htm' in finding_link.get_attribute('href'):
								#print(finding_link.get_attribute('href'))
								if 'billtext' in finding_link.get_attribute('href'):
									#print(finding_link.get_attribute('href'))
									soup = make_soup(finding_link.get_attribute('href'))
									time.sleep(.5)
									intro_text_saved = []
									for bill_intro_text in soup.findAll():
										#print(bill_intro_text.text)
										intro_text_saved.append(bill_intro_text.text)
									intr = ' '.join(intro_text_saved)
									create_json.append(dict(
										{'bill_main_page': _list_of_urls,
										 'bill_sum_url': 'https://capitol.texas.gov/BillLookup/'+bill_summary_url,
										 'bill_enrolled_text_url': finding_link.get_attribute('href'),
										 'bill_summary_text': sumt,
										 'bill_enrolled_text': ent,
										 'bill_intro_text': intr,
										}
										))
				except Exception as e:
					print(e)
					pass
		try:
			driver.quit()
			json_data = json.dumps(create_json, indent=4)
			time.sleep(.5)
			with open('21_All__Texas_Bills.json','w') as f:
				f.write(json_data)	
		except Exception as e:
			print(e)
			pass							

except Exception as e:
	print(e)
	pass


				#<a id="lnkBillSumm" onclick="JavaScript:window.open('BillSummary.aspx?LegSess=75R&amp;Bill=HB1','BS','');" href="#">Enrolled Bill Summary</a>
					



