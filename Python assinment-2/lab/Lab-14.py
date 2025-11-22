#Write a Python program to merge two lists into one dictionary using a loop.

# Define two lists
keys = ["name", "age", "city", "profession"]
values = ["Priya", 27, "Delhi", "Artist"]

# Initialize an empty dictionary
merged_dict = {}

# Loop through the lists and add items to the dictionary
for i in range(len(keys)):
    merged_dict[keys[i]] = values[i]

# Print the resulting dictionary
print("Merged dictionary:")
print(merged_dict)
