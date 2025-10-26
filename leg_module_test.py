#to test different modules before i start adding them to the main project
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




website ='https://capitol.texas.gov/BillLookup/History.aspx?LegSess=89R&Bill=SB1'
def make_soup(url):
	thepage = urllib.request.urlopen(url)
	soupdata = BeautifulSoup(thepage, "lxml")
	return soupdata

soup = make_soup(website)

for bill_num in soup.findAll('span',id='usrBillInfoTabs_lblBill'):
	print(bill_num.text)

for data in soup.findAll('td', id = 'cellAuthors'):# type of data from website
	print(data.text)
	author = data.text

for data in soup.findAll('td', id = 'cellCaptionText'):# type of data from website
	print(data.text)
	caption = data.text

for bill_status in soup.findAll('td', id = 'cellComm1CommitteeStatus'):# type of data from website
	print(bill_status.text)
	bstat = bill_status.text

for data in soup.findAll('td', id = 'cellComm1Committee'):# type of data from website
	for href in data.findAll('a'):
		if href is None:
			print('no committees yet')
			pass
		else:
			print('https://capitol.texas.gov/Committees/'+href.get('href'))
			#committees.append('https://capitol.texas.gov/Committees/'+href.get('href'))

for data in soup.findAll('td', id = 'cellLastAction'):# type of data from website
	print(data.text)
	last_action = data.text

for data in soup.findAll('a', class_ = 'enabledButNotActive'):# type of data from website
	if 'Text' in data.get('href'):
		print(data)