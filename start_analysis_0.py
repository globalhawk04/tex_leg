import re
import json
import matplotlib.pyplot as plt
import pandas as pd

# File paths
input_file = 'merged_texas_bills.json'
output_file = 'cleaned_texas_leg_data.json'
histogram_file = 'bill_length_histogram.png'

def clean_text(text):
    """Cleans whitespace and specific problematic characters from text."""
    if not isinstance(text, str):
        return "" # or handle non-string data differently

    text = re.sub(r'\s+', ' ', text)
    text = text.replace('\xa0', ' ')
    text = text.replace('\u200B', '')
    text = text.replace('\u00A0', ' ')
    text = text.replace('b/n/f', '')
    text = text.replace('/s/', '')
    text = text.replace('__','')
    text = text.replace('\t','')
    text = text.replace('\r','')
    return text.strip()

# Data storage
count_bill_sum_text = []
count_bill_enr_text = []
percent = []
cleaned_data = []  # Store cleaned and filtered data for JSON output

# Load data
with open(input_file, 'r', encoding='utf-8') as f:
    data = json.load(f)

# Data cleaning and filtering
total_entries = len(data)
skipped_count = 0
for key in data:
    try:
        #Data type check
        if isinstance(key['bill_summary_text'], str) and isinstance(key['bill_enrolled_text'], str):
          #Initial length check
            if len(key['bill_summary_text']) > 100 and len(key['bill_enrolled_text']) > 0:
                  sum_text = key['bill_summary_text']
                  enr_text = key['bill_enrolled_text']
                  sum_cleaned_text = clean_text(sum_text)
                  enr_cleaned_text = clean_text(enr_text)

                  # best fit logic (do this step after cleaning)
                  ratio = len(sum_cleaned_text)/len(enr_cleaned_text)
                  if 0.1 < ratio < 1:

                      #Count of data
                      x = len(key['bill_summary_text'])
                      y = len(key['bill_enrolled_text'])

                      count_bill_sum_text.append(x)
                      count_bill_enr_text.append(y)

                      percent.append(ratio)
                      cleaned_data.append(
                          {'enrolled_text': enr_cleaned_text,
                           'summary_text': sum_cleaned_text}
                      )
                  else:
                      skipped_count +=1  # update log
                      print("Text does not fall into best fit")
            else:
                skipped_count +=1 # update log
                print("Length of text is not big enough")
        else:
            skipped_count += 1 # update log
            print("Summary or Enrolled texts are not strings")

    except KeyError as e:
        skipped_count += 1  # update log
        print(f"KeyError: {e}. Skipping this entry.")
    except Exception as e:
        skipped_count += 1  #update log
        print(f"An unexpected error occurred: {e}")
#Log results of process

data_saved = len(cleaned_data)
data_skipped = skipped_count

print(f"Original data: {total_entries}")
print(f"Final length saved: {data_saved}")
print(f"Number of text that didn't pass:{skipped_count}")

data_loss_ratio = skipped_count / total_entries
print(f"Percentage lost: {data_loss_ratio:.2%}")
# Create histogram
df = pd.DataFrame({'percent': percent})
plt.figure(figsize=(10,6))
plt.hist(df['percent'], bins=500, color='skyblue', edgecolor='black') # Adjust 'bins' as needed
plt.title('Distribution of Summary Text to Enrolled Text ratio')
plt.xlabel('ratio of summary to enrolled texts')
plt.ylabel('Frequency')
plt.grid(True)
plt.savefig(histogram_file)

# Save cleaned data to JSON file
json_data = json.dumps(cleaned_data, indent=4, ensure_ascii=False)
with open(output_file, 'w', encoding='utf-8') as f:
    f.write(json_data)

print(f"Cleaned data saved to {output_file}")

'''

og code:
import re
import json

f = open('merged_texas_bills.json')
data = json.load(f)

def clean_text(text):
    """Cleans whitespace and specific problematic characters from text."""
    # 1. Remove most common whitespace
    text = re.sub(r'\s+', ' ', text)
    # 2. Replace non-breaking space (if present)
    text = text.replace('\xa0', ' ')
     # 3. Replace other common problematic whitespace characters (if present)
    text = text.replace('\u200B', '') # Zero-width space
    text = text.replace('\u00A0', ' ') # Non-breaking space (another way to represent it)
    text = text.replace('b/n/f', '')
    text = text.replace('/s/', '')
    text = text.replace('__','')
    text = text.replace('\t','')   # tabs
    text = text.replace('\r','')   # carriage returns
    return text.strip() # Remove leading/trailing spaces

count_bill_sum_text = []
count_bill_enr_text = []
cleaned_enr = []
cleaned_sum = []
percent = []

create_json = []

for key in data:
    #print(key.keys())
    if len(key['bill_summary_text']) > 100 and len(key['bill_enrolled_text']) > 0:
        #count function
        x = len(key['bill_summary_text'])
        y = len(key['bill_enrolled_text'])
        #print(x)
        count_bill_sum_text.append(x)
        count_bill_enr_text.append(y)
        #clean_function
        sum_text = key['bill_summary_text']
        enr_text = key['bill_enrolled_text']
        sum_cleaned_text = clean_text(sum_text)
        enr_cleaned_text = clean_text(enr_text)

        try:
            #trimming data for best fit
            if 0.1 < len(sum_cleaned_text)/len(enr_cleaned_text) < 1:
                percent.append(x/y)
                cleaned_enr.append(enr_cleaned_text)
                cleaned_sum.append(sum_cleaned_text)
                create_json.append(dict(
                    {'enrolled_text':enr_cleaned_text,
                     'summary_text': sum_cleaned_text,
                    }))
        except Exception as e:
            print(e)

#checking to see how much data was lost
print(len(count_bill_sum_text))
print(len(count_bill_enr_text))
print(len(percent))

#graphing ratio of sum to erolled for best fit visual
import matplotlib.pyplot as plt
import pandas as pd
df = pd.DataFrame({'percent': percent,})
plt.figure(figsize=(10,6))
plt.hist(df['percent'], bins=500, color=('skyblue'), edgecolor='black') # Adjust 'bins' as needed
plt.title('Distribution of Bill Lengths')
plt.xlabel('number of words')
plt.ylabel('Frquency')
plt.grid(True)
plt.savefig('bill_length_histogram.png')

json_data = json.dumps(create_json, indent=4)
with open('cleaned_texas_leg_data.json', 'w') as f:
    f.write(json_data)

Suggestions and Key Steps Checklist

    Overall Structure: Your code is well-structured and easy to follow. It loads the data, cleans it, filters it, generates statistics, visualizes the data, and saves it. Good job!
    Clarity It is good that you are using a single .py file to perform each step. However, it is not generally recommended. You should create different files, each with a specific purpose. One for cleaning the text, another for splitting into training and testing, and another for analyzing the lengths.
    Variable Names Use descriptive variable names to make it clear what the code is doing. Try to avoid using single letter variable names such as x and y.
    Loading JSON Data: I recommend you load your data with the encoding = 'utf-8', in case your text data contains those special characters.
    Cleaning Function:
        You're handling the whitespace and character replacements well.
        Consider logging the number of entries removed and the length after the cleaning, so you can see a sense of how much noise you are removing.
    Filtering Data (Best Fit):
        Your filter based on the ratio of summary length to enrolled text length is a good idea to select the data of the highest quality.
        If there are no known legal restrictions, it may be worth considering to summarize bills that do not have a summary or those that have summaries that are less than 100 words.
    Data Loss: You print the lengths of count_bill_sum_text, count_bill_enr_text, and percent. However, these do not perfectly show how much data is being lost. The count_bill_... lists keep track of the summary and enrolled texts that are more than 100 and 0, respectively. However, this list does not include the data points for those that do not fit the length distribution 0.1 < len(sum_cleaned_text)/len(enr_cleaned_text) < 1, it would be good to log what fraction of the data is being thrown out here.
    Histograms: The number of bins affects the visual that you are creating, depending on the use case, that may be good, but that may be bad. Keep it in mind.
    Error Handling: You're using a try...except block within the loop, which is great for preventing the script from crashing if there are data inconsistencies. However, right now you are just printing the error, but you should consider taking a better approach here. Consider either logging the text data that is being excluded, or attempting to fix it.
    Data Types You are checking the length of the enrolled and summary text using len(key['bill_enrolled_text']) > 0 however, it is possible that this test passes but that you are still providing a non-text to your clean_text function. To resolve this, you can add some validation:

if isinstance(key['bill_summary_text'], str) and isinstance(key['bill_enrolled_text'], str) and len(key['bill_summary_text']) > 100 and len(key['bill_enrolled_text'])>0:

    Json dumps When you write to the JSON file, you should also specify the ensure_ascii = False parameter. This is so that special UTF-8 characters from the data aren't changed to escaped characters.
    Best Fit Logic: There might be a flaw in the code that performs the "best fit" approach. The condition 0.1 < len(sum_cleaned_text)/len(enr_cleaned_text) < 1 is taking x/y with x and y being the lengths before cleaning, so it doesn't necessarily fit with the condition that you are enforcing. It is recommended that you calculate these ratios after cleaning the text.
    Check for empty files: You should check whether any values are saved to the cleaned_texas_leg_data.json file, which is more important than throwing an error. It would be good to confirm that after each step, the code doesn't accidentally delete important information.
    Code Formatting: Consider using a code formatter like black or autopep8 to ensure consistent formatting and readability.

Missing Critical Steps

    Data Statistics: The current visual only keeps track of the len(summary_text)/len(enrolled_text). You should analyze each column for summary statistics, to make sure that your process isn't excluding too much data. You should also check to see if there is any bias for the length distribution for your dataset.

'''