import json

# List of file names to load
file_names = [
    '9_All__Texas_Bills.json',
    '8_All__Texas_Bills.json',
    '7_All__Texas_Bills.json',
    '6_All__Texas_Bills.json',
    '5_All__Texas_Bills.json',
    '4_All__Texas_Bills.json',
    '3_All__Texas_Bills.json',
    '2_All__Texas_Bills.json',
    '1_All__Texas_Bills.json'
]

# Initialize an empty list to hold all the data
merged_data = []

# Loop through each file name
for file_name in file_names:
    try:
        with open(file_name, 'r') as f:
            data = json.load(f) # Load data
            if isinstance(data, list): # Check if it's a list
               merged_data.extend(data) # Extend the merged list by individual json objects
            elif isinstance(data, dict): # If the data is a single dict, append to the list
                merged_data.append(data)
            else:
                print(f"Warning: Unexpected data structure in {file_name}. Skipping.")
    except FileNotFoundError:
        print(f"Error: File {file_name} not found. Skipping.")
    except json.JSONDecodeError:
        print(f"Error: Could not decode JSON in {file_name}. Skipping.")


# Save the merged data to a new JSON file
with open('merged_texas_bills.json', 'w') as outfile:
    json.dump(merged_data, outfile, indent=4)  # Use indent for readability

print("Merged data saved to merged_texas_bills.json")