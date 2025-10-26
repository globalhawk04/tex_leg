#searching the json to find tags

import json
import pandas as pd
import datetime
import time


now = datetime.datetime.now()
datetime_str = now.strftime("%m-%d-%Y-%H:%M:%S")

# Opening JSON file
# returns JSON object as
# a dictionary
with open('New_All_Texas_Senate_Bills.json') as f:
    senate_data = json.load(f)

with open('New_All_Texas_House_Bills.json') as f:
    house_data = json.load(f)

merge_leg = senate_data + house_data
how_many = input('how many key words you looking for? ')

search_terms = []

for x in range(0,int(how_many)):
    user_input = input('enter a search term: ')
    search_terms.append(user_input)
    
print(search_terms)

text = []
num_matches = []
match_words = []
url = []
bill_matched = []
bill = []

text_all = []
num_matches_all = []
match_words_all = []
url_all = []

for key in merge_leg:
    #print(key['Bill Text'])
    store = 0
    matches = []
    for key_words in search_terms:
        if key_words.lower() in key['Bill Text']:
            store +=1
            matches.append(key_words)

    if store == int(how_many):
        #names_all.append(key['name'])
        num_matches_all.append(store)
        match_words_all.append(' '.join(matches))
        #url_all.append(key['hb text url'])
        bill_matched.append(key['Bill Main Url'])
        #print(key['Bill Main Url'])

    if store > 0:
        #hb_bill.append(key['hb num'])
        url.append(key['Bill Main Url'])
        #text.append(key['Last Action'])
        num_matches.append(store)
        match_words.append(' '.join(matches))
        
print(num_matches_all,url_all)    

#import a time stamp for the file name

df = pd.DataFrame({'url':url,'matches':num_matches})
df.to_csv('saved_searched/'+datetime_str+ '_'+str(search_terms)+'_results.csv') 
         
     
