##


#https://capitol.texas.gov/tlodocs/89R/billtext/pdf/HB00020I.pdf#navpanes=0
#https://capitol.texas.gov/tlodocs/89R/billtext/pdf/HB00001I.pdf#navpanes=0

import urllib
import urllib.request
from bs4 import BeautifulSoup
import os
import re
import string
import json
import time


HBSB = 'HB'
typeofdoc = 'I' #introduced
typeofdoc1 ='H' #house committee report
typeofdoc2 = 'E' #engrossed
typeofdoc3 ='S' #sentate comittee report
typeofdoc4 ='F' #final doc
create_json = []

for bnum in range(151,2112):
	if bnum <= 9 :
		bnum = '0000'+ str(bnum)
		#print(bnum)
	elif 10 <= bnum <= 99:
		bnum = '000'+ str(bnum)
		#print(bnum)
	elif 100 <= bnum <= 999 :
		bnum = '00'+ str(bnum)
		#print(bnum)
	elif bnum >= 1000:
		bnum = '0'+ str(bnum)
		#print(bnum)

	try:
		website ='http://www.legis.state.tx.us/tlodocs/89R/billtext/html/'+HBSB+str(bnum)+typeofdoc+'.htm'
				# 'https://capitol.texas.gov/tlodocs/89R/billtext/html/HB02052I.htm'
				# 'https://capitol.texas.gov/tlodocs/89R/billtext/html/HB00021I.htm'
		#print(website)
		#website1 = 'http://www.legis.state.tx.us/tlodocs/85R/billtext/html/'+HBSB+bnum+typeofdoc1+'.htm'
		#website2 = 'http://www.legis.state.tx.us/tlodocs/85R/billtext/html/'+HBSB+bnum+typeofdoc2+'.htm'
		#website3 = 'http://www.legis.state.tx.us/tlodocs/85R/billtext/html/'+HBSB+bnum+typeofdoc3+'.htm'
		#website4 = 'http://www.legis.state.tx.us/tlodocs/85R/billtext/html/'+HBSB+bnum+typeofdoc4+'.htm'
		def make_soup1(url):
			thepage = urllib.request.urlopen(url)
			soupdata = BeautifulSoup(thepage, "lxml")
			return soupdata
		hrbillsaved=[] # saves everything into a list
		soup = make_soup1(website)# the website i am scraping from
		for record in soup.findAll('tr'): #type of data
			for data in record.findAll('td'): # type of data from website
				#print(data.text)
				hrbillsaved.append(data.text)
		x = ' '.join(hrbillsaved)
		print(x)
		create_json.append(dict(
			{'hb num':HBSB + str(bnum),
			 'hb text url': website,
			 'bill_text': x,
			}))
	except Exception as e:
		print(str(e))

	json_data = json.dumps(create_json, indent=4)
	time.sleep(2)
	with open('Texas_House_Bills.json','w') as f:
		f.write(json_data)

HBSB = 'SB'
typeofdoc = 'I' #introduced
typeofdoc1 ='H' #house committee report
typeofdoc2 = 'E' #engrossed
typeofdoc3 ='S' #sentate comittee report
typeofdoc4 ='F' #final doc
create_json = []

for bnum in range(40,908):
	if bnum <= 9 :
		bnum = '0000'+ str(bnum)
		#print(bnum)
	elif 10 <= bnum <= 99:
		bnum = '000'+ str(bnum)
		#print(bnum)
	elif 100 <= bnum <= 999 :
		bnum = '00'+ str(bnum)
		#print(bnum)
	elif bnum >= 1000:
		bnum = '0'+ str(bnum)
		#print(bnum)

	try:
		website ='http://www.legis.state.tx.us/tlodocs/89R/billtext/html/'+HBSB+str(bnum)+typeofdoc+'.htm'
				# 'https://capitol.texas.gov/tlodocs/89R/billtext/html/HB02052I.htm'
				# 'https://capitol.texas.gov/tlodocs/89R/billtext/html/HB00021I.htm'
		#print(website)
		#website1 = 'http://www.legis.state.tx.us/tlodocs/85R/billtext/html/'+HBSB+bnum+typeofdoc1+'.htm'
		#website2 = 'http://www.legis.state.tx.us/tlodocs/85R/billtext/html/'+HBSB+bnum+typeofdoc2+'.htm'
		#website3 = 'http://www.legis.state.tx.us/tlodocs/85R/billtext/html/'+HBSB+bnum+typeofdoc3+'.htm'
		#website4 = 'http://www.legis.state.tx.us/tlodocs/85R/billtext/html/'+HBSB+bnum+typeofdoc4+'.htm'
		def make_soup1(url):
			thepage = urllib.request.urlopen(url)
			soupdata = BeautifulSoup(thepage, "lxml")
			return soupdata
		hrbillsaved=[] # saves everything into a list
		soup = make_soup1(website)# the website i am scraping from
		for record in soup.findAll('tr'): #type of data
			for data in record.findAll('td'): # type of data from website
				#print(data.text)
				hrbillsaved.append(data.text)
		x = ' '.join(hrbillsaved)
		print(x)
		create_json.append(dict(
			{'hb num':HBSB + str(bnum),
			 'hb text url': website,
			 'bill_text': x,
			}))
	except Exception as e:
		print(str(e))

	json_data = json.dumps(create_json, indent=4)
	time.sleep(2)
	with open('Texas_Senate_Bills.json','w') as f:
		f.write(json_data)



'''
import csv
import time
import pandas as pd
import json
import requests 
# i may need to go into the docs on this one
import PyPDF2
import io
import selenium
from selenium import webdriver
from bs4 import BeautifulSoup
from selenium.webdriver.chrome.service import Service 
from selenium.webdriver.common.by import By 
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC 
import time


house_bills ="https://capitol.texas.gov/Reports/Report.aspx?LegSess=89R&ID=housefiled"
all_house_bills = []

try:
	options = webdriver.ChromeOptions()
	options.add_argument('--ignore-certificate-errors')
	options.add_argument('--incognito')
	service = Service(executable_path='/bin/chromedriver')
	driver = webdriver.Chrome(service=service, options=options)
	driver.get(house_bills)
	time.sleep(3)
	#remember to put a space acter the comma on xpath if not it will not read 
	#download_button = driver.find_elements(By.XPATH, '//a')
	next_page = driver.find_elements(By.XPATH, "//a")
	if next_page:
		for x in next_page:
			#print(x.get_attribute('href'))
			all_house_bills.append(x.get_attribute('href'))

except Exception as e:
	print(e)
driver.quit()


all_house_bills= ['https://capitol.texas.gov/BillLookup/Text.aspx?LegSess=89R&Bill=HB1657']
all_house_bills_text = []

for all_text in all_house_bills:

	try:
		options = webdriver.ChromeOptions()
		options.add_argument('--ignore-certificate-errors')
		options.add_argument('--incognito')
		service = Service(executable_path='/bin/chromedriver')
		driver = webdriver.Chrome(service=service, options=options)
		driver.get(all_text)
		time.sleep(3)
		#remember to put a space acter the comma on xpath if not it will not read 
		#download_button = driver.find_elements(By.XPATH, '//a')
		next_page = driver.find_elements(By.XPATH, "//a")
		if next_page:
			for x in next_page:
				if x.get_attribute('href') is None:
					print('none')
				elif 'Text.aspx?' in x.get_attribute('href'):
					print(x.get_attribute('href'))
					all_house_bills_text.append(x.get_attribute('href'))


	except Exception as e:
		print(e)
	driver.quit()

'''
