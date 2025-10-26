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



#here i am going to adjust this program so it scans the current json list first
#then only updates the ones that are new.
# i am also going to grab the committee 
# it is td id cellComm1Committee and has Committee in the aref
# so actually i am going to hold off on the scan version first because i want to make
# sure that i have all the committee links embedded
# the trick to this will be to add a if condition to get the second committee when it comes
# because bills have to be passed by both houses
# but for tonight i think i will just focus on getting the committee then go from there

# start thinking about using these: lambda x: x and x.startswith(''))


create_json = []

def make_soup1(url):
	thepage = urllib.request.urlopen(url)
	soupdata = BeautifulSoup(thepage, "lxml")
	return soupdata
'''
house_list_of_urls = []


website ='https://capitol.texas.gov/Reports/Report.aspx?LegSess=89R&ID=senatefiled'

soup = make_soup1(website)
time.sleep(1)
for record in soup.findAll('tr'): #type of data
	for data in record.findAll('a'):# type of data from website
		#print(data.get('href'))
		house_list_of_urls.append(data.get('href'))

#print(len(house_list_of_urls))

'''


#for list_of_urls in house_list_of_urls:
#for list_of_urls in range(0,1):
	##print(list_of_urls)
	#time.sleep(1)
list_of_urls = 'https://capitol.texas.gov/BillLookup/History.aspx?LegSess=89R&Bill=SB1'

try:
	hrbillsaved=[] # saves everything into a list
	soup = make_soup1(list_of_urls)# the website i am scraping from
	time.sleep(1)
	for record in soup.findAll('tr'): #type of data
		for data in record.findAll('td', id = 'cellAuthors'):# type of data from website
			print(data.text)
			author = data.text
	for record in soup.findAll('tr'): #type of data
		for data in record.findAll('td', id = 'cellCaptionText'):# type of data from website
			print(data.text)
			caption = data.text
	for record in soup.findAll('tr'): #type of data
		for bill_status in record.findAll('td', id = 'cellComm1CommitteeStatus'):# type of data from website
			print(bill_status.text)
			bstat = bill_status.text
	committees = []
	for record in soup.findAll('tr'): #type of data
		for data in record.findAll('td', id = 'cellComm1Committee'):# type of data from website
			for href in data.findAll('a'):
				if href is None:
					print('no committees yet')
					pass
				else:
					print('https://capitol.texas.gov/Committees/'+href.get('href'))
					committees.append('https://capitol.texas.gov/Committees/'+href.get('href'))

			caption = data.text
	for record in soup.findAll('tr'): #type of data
		for data in record.findAll('td', id = 'cellLastAction'):# type of data from website
			print(data.text)

			last_action = data.text
	for record in soup.findAll('tr'): #type of data
		for data in record.findAll('a', class_ = 'enabledButNotActive'):# type of data from website
			if 'Text' in data.get('href'):
				bill_text_url ='https://capitol.texas.gov/BillLookup/'+data.get('href')
				time.sleep(1)
				soup = make_soup1(bill_text_url)
				for record in soup.findAll('tr'): #type of data
					for data in record.findAll('a'):
						##print(data.get('href'))
						if data.get('href') is None:
							##print('none')
							pass
						elif 'html' in data.get('href'):
							#time.sleep(1)
							#print(data.get('href'))
							bill_text_html = 'https://capitol.texas.gov/'+data.get('href')
							time.sleep(1)
							soup = make_soup1(bill_text_html)# the website i am scraping from
							for record in soup.findAll('tr'): #type of data
								for data in record.findAll('td'): # type of data from website
									##print(data.text)
									data.text.strip()
									hrbillsaved.append(data.text)
							bill = ' '.join(hrbillsaved)
							bill_strip = bill.strip()
							##print(bill_strip)

							create_json.append(dict(
								{'Bill Main Url': list_of_urls,
								 'Author': author,
								 'Caption': caption,
								 'Status': bstat,
								 'Commitee': committees,
								 'Last Action': last_action,
								 'Bill Text Url': bill_text_url,
								 'Bill Text HTML': bill_text_html,
								 'Bill Text': bill
								}))
		#for data in record.findAll('a'):
			##print(data.get('href')
except Exception as e:
	print(str(e))
	pass
json_data = json.dumps(create_json, indent=4)

with open('New_All_Texas_Senate_Bills.json','w') as f:
	f.write(json_data)


import urllib
import urllib.request
from bs4 import BeautifulSoup
import os
import re
import string
import json
import time


house_list_of_urls = []
create_json = []

website ='https://capitol.texas.gov/Reports/Report.aspx?LegSess=89R&ID=housefiled'
def make_soup1(url):
	thepage = urllib.request.urlopen(url)
	soupdata = BeautifulSoup(thepage, "lxml")
	return soupdata
soup = make_soup1(website)
time.sleep(1)
for record in soup.findAll('tr'): #type of data
	for data in record.findAll('a'):# type of data from website
		print(data.get('href'))
		house_list_of_urls.append(data.get('href'))

print(len(house_list_of_urls))

for list_of_urls in house_list_of_urls:
	#print(list_of_urls)


	try:
		hrbillsaved=[] # saves everything into a list
		soup = make_soup1(list_of_urls)# the website i am scraping from
		time.sleep(1)
		for record in soup.findAll('tr'): #type of data
			for data in record.findAll('td', id = 'cellAuthors'):# type of data from website
				print(data.text)
				author = data.text
		for record in soup.findAll('tr'): #type of data
			for data in record.findAll('td', id = 'cellCaptionText'):# type of data from website
				print(data.text)
				caption = data.text
		for record in soup.findAll('tr'): #type of data
			for data in record.findAll('td', id = 'cellLastAction'):# type of data from website
				print(data.text)
				last_action = data.text
		for record in soup.findAll('tr'): #type of data
			for data in record.findAll('a', class_ = 'enabledButNotActive'):# type of data from website
				if 'Text' in data.get('href'):
					bill_text_url ='https://capitol.texas.gov/BillLookup/'+data.get('href')
					time.sleep(1)
					soup = make_soup1(bill_text_url)
					for record in soup.findAll('tr'): #type of data
						for data in record.findAll('a'):
							#print(data.get('href'))
							if data.get('href') is None:
								#print('none')
								pass
							elif 'html' in data.get('href'):
								#print(data.get('href'))
								bill_text_html = 'https://capitol.texas.gov/'+data.get('href')
								time.sleep(1)
								soup = make_soup1(bill_text_html)# the website i am scraping from
								for record in soup.findAll('tr'): #type of data
									for data in record.findAll('td'): # type of data from website
										#print(data.text)
										data.text.strip()
										hrbillsaved.append(data.text)
								bill = ' '.join(hrbillsaved)
								bill_strip = bill.strip()
								print(bill_strip)

								create_json.append(dict(
									{'Bill Main Url': list_of_urls,
									 'Author': author,
									 'Caption': caption,
									 'Last Action': last_action,
									 'Bill Text Url': bill_text_url,
									 'Bill Text HTML': bill_text_html,
									 'Bill Text': bill
									}))
			#for data in record.findAll('a'):
				#print(data.get('href')
	except Exception as e:
		print(str(e))
	json_data = json.dumps(create_json, indent=4)
	time.sleep(2)
	with open('New_All_Texas_House_Bills.json','w') as f:
		f.write(json_data)

driver.quit()
