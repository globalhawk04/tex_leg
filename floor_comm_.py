#to search committee info you need to get the committee code which is at the end of the url string
#https://capitol.texas.gov/Committees/MeetingsByCmte.aspx?Leg=89&Chamber=S&CmteCode=C540
#https://capitol.texas.gov/Committees/MeetingsByCmte.aspx?Leg=89&Chamber=S&CmteCode=C500
#the committee code is the 3 digit code at the end of the committee href

import urllib
import urllib.request
from bs4 import BeautifulSoup
import json
import re


house_committee_main_page = 'https://capitol.texas.gov/Committees/Committees.aspx?Chamber=H'

senate_committee_main_page = 'https://capitol.texas.gov/Committees/Committees.aspx?Chamber=S'

#https://capitol.texas.gov/tlodocs/89R/schedules/html/C5402025021409001.HTM
#https://capitol.texas.gov/tlodocs/89R/schedules/html/C5402025021309001.HTM
#https://capitol.texas.gov/tlodocs/89R/schedules/html/C5402025021209001.HTM
#https://capitol.texas.gov/tlodocs/89R/schedules/html/C5402025021109001.HTM
#https://capitol.texas.gov/tlodocs/89R/schedules/html/C5402025021010001.HTM
#https://capitol.texas.gov/tlodocs/89R/schedules/html/C5002025012809001.HTM
#
#so basically the way this 


def make_soup(url):
	thepage = urllib.request.urlopen(url)
	soupdata = BeautifulSoup(thepage,'lxml')
	return soupdata


soup = make_soup(house_committee_main_page)

committee_site = []
create_json = []
for record in soup.findAll('a',id='CmteList'):
	#print(record.text)
	#print(record.get('href'))
	committee_site.append(record.get('href'))

print(len(committee_site))

key_words = ['SB 1','SB 2']
scrolling = ['https://capitol.texas.gov/Committees/MeetingsByCmte.aspx?Leg=89&Chamber=S&CmteCode=C532','https://capitol.texas.gov/Committees/MeetingsByCmte.aspx?Leg=89&Chamber=S&CmteCode=C540']

for x in scrolling:
	committee_soup = make_soup(x)
	meeting_info = []
	meeting_information = []
	for record in committee_soup.findAll():
		if record.get('href') is None:
			pass
		elif 'schedules/html' in record.get('href'):
			#print(record.get('href'))
			meeting_soup = make_soup('https://capitol.texas.gov'+record.get('href'))
			for searching_text in meeting_soup.findAll('p'):
				#print(searching_text.text)
				for y in key_words:
					if y in searching_text.text:
						#print(y)
						information =[]
						tables = meeting_soup.findAll('table', class_="MsoNormalTable")
						target_table = tables[1]
						p_tags = target_table.find_all('p', class_='MsoNormal')
						for p in p_tags:
							text = p.get_text(strip=True)
							information.append(text)
						finish_up = ' '.join(information)
						cleaned_text = finish_up.replace("\xa0", " ").replace("\r\n", "").strip()
						cleaned_text = re.sub(r'\s+', ' ', cleaned_text).strip()
						if cleaned_text not in meeting_information:
							meeting_information.append(cleaned_text)
							print(cleaned_text)
							create_json.append(dict(
								{'Bill Name': y,
								 'Meeting Information': cleaned_text,
								}))
							#print(meeting_information)

				json_data = json.dumps(create_json, indent=4)

				with open('Bill_Committee_Meetings.json','w') as f:
					f.write(json_data)


		#if 'No meetings have been scheduled for this committee.' in record.text:
			#print('no meetings yo')
			#pass


	#notice = make_soup('https://capitol.texas.gov/tlodocs/89R/schedules/html/C5402025021209001.HTM')


