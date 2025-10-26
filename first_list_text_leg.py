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


# so two checks one for enrolled one for enrolled bill summary 

# thing is the enrooled bill summary url is embedded in a javasrcitp window open.  i wonder if this is done with bs4

import csv
import time
import pandas as pd
import json
import requests
import PyPDF2
import io
import json
import urllib
import urllib.request

import time
from bs4 import BeautifulSoup 
import selenium
from selenium import webdriver
from selenium.webdriver.chrome.service import Service 
from selenium.webdriver.common.by import By 
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC 


create_json = []


def make_soup(url):
	thepage = urllib.request.urlopen(url)
	soupdata = BeautifulSoup(thepage,'lxml')
	return soupdata

# if you wanted to use bs4 to grab the enrolled bill text url you would use this:
#	soup = make_soup('https://capitol.texas.gov/BillLookup/Text.aspx?LegSess=75R&Bill=HB3')
#	time.sleep(1)

#	for finding_text_url in soup.findAll('tr'):
#		for finding_next in finding_text_url.findAll('a'):
#			print(finding_next.get('href'))
			
house_urls = []

for house in range(70,75):
	time.sleep(5)

	try:

		#house_urls = []
		
		create_json = []

		#website ='https://capitol.texas.gov/Reports/Report.aspx?LegSess='+str(house)+'R&ID=housefiled'
		website ='https://capitol.texas.gov/Reports/Report.aspx?LegSess='+str(house)+'R&ID=passed'

		def make_soup1(url):
			thepage = urllib.request.urlopen(url)
			soupdata = BeautifulSoup(thepage, "lxml")
			return soupdata
		soup = make_soup1(website)
		time.sleep(5)
		for record in soup.findAll('tr'): #type of data
			for data in record.findAll('a'):# type of data from website
				#print(data.get('href'))
				house_urls.append(data.get('href'))
		print('there are ')
		print(len(house_urls))
		print('passed bills ')
		print('during the '+ str(house)+' session')
		print('#################################')


	except Exception as e:
		print(e)
	df = pd.DataFrame({'passed_url':house_urls})
	df.to_csv('oldest_texas_leg_passed_both_housed_list.csv')


'''
		for house_list_of_urls in house_urls:
			#print(house_list_of_urls)
			soup = make_soup(house_list_of_urls)
			for a in soup.findAll('a'):
				if a.get('href') is None:
					print('none')
				elif 'Text.aspx?' in a.get('href'):
					print(a.get('href'))

					options = webdriver.ChromeOptions()
					options.add_argument('--ignore-certificate-errors')
					options.add_argument('--incognito')
					service = Service(executable_path='/bin/chromedriver')  # make sure this path is correct
					driver = webdriver.Chrome(service=service, options=options)
					driver.get('https://capitol.texas.gov/BillLookup/'+a.get('href'))
					time.sleep(5)
					try:
						bill_summary_link = driver.find_element(By.ID, 'lnkBillSumm')
						print(bill_summary_link)
					except Exception as e:
						print('no bill summary link')
						sumt = ('no bill summary link')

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

					print('https://capitol.texas.gov/BillLookup/'+bill_summary_url)

					soup = make_soup('https://capitol.texas.gov/BillLookup/'+bill_summary_url)
					time.sleep(5)
					sum_text_saved = []
					for bill_sum_text in soup.findAll():
						print(bill_sum_text.text.strip())
						sum_text_saved.append(bill_sum_text.text.strip())
					sumt = ' '.join(sum_text_saved)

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
									time.sleep(5)
									enrolled_text_saved = []
									for bill_enrolled_text in soup.findAll():
										print(bill_enrolled_text.text)
										enrolled_text_saved.append(bill_enrolled_text.text)

									ent.append(' '.join(enrolled_text_saved))

					if bill_enrolled_text_link:
						for finding_link in bill_enrolled_text_link:
							#print(finding_link.get_attribute('href'))
							if finding_link.get_attribute('href') is None:
								pass
							elif 'I.htm' in finding_link.get_attribute('href'):
								#print(finding_link.get_attribute('href'))
								
								if 'billtext' in finding_link.get_attribute('href'):
									print(finding_link.get_attribute('href'))
									soup = make_soup(finding_link.get_attribute('href'))
									time.sleep(5)
									intro_text_saved = []
									for bill_intro_text in soup.findAll():
										print(bill_intro_text.text)
										intro_text_saved.append(bill_intro_text.text)

									intr = ' '.join(intro_text_saved)
									create_json.append(dict(

										{'bill_main_page': house_list_of_urls,
										 'bill_sum_url': 'https://capitol.texas.gov/BillLookup/'+bill_summary_url,
										 'bill_enrolled_text_url': finding_link.get_attribute('href'),
										 'bill_summary_text': sumt,
										 'bill_enrolled_text': ent,
										 'bill_intro_text': intr,
										}
										))
			driver.quit()
			json_data = json.dumps(create_json, indent=4)
			time.sleep(2)
			with open('All_Texas_Senate_Bills.json','w') as f:
				f.write(json_data)								

	except Exception as e:
		print(e)


					#<a id="lnkBillSumm" onclick="JavaScript:window.open('BillSummary.aspx?LegSess=75R&amp;Bill=HB1','BS','');" href="#">Enrolled Bill Summary</a>
					

'''




