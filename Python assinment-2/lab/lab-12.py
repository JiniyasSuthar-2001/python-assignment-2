# Write a Python program to access values using dictionary keys.


# Define a dictionary
my_dict = {
    "name": "jiniyas",
    "age": 30,
    "city": "gandhinagar",
    "profession": "Developer"
}

# Access values using keys
print("Name:", my_dict["name"])
print("Age:", my_dict["age"])
print("City:", my_dict["city"])
print("Profession:", my_dict["profession"])

# Using get() method to access a key that might not exist (returns None or default)
print("Country:", my_dict.get("country"))  # Returns None because 'country' key doesn't exist
print("Country with default:", my_dict.get("country", "USA"))  # Returns default value "USA"
