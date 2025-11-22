#Write a Python program to create a tuple with multiple data types


# Create a tuple with multiple data types
mixed_tuple = (25, "Hello", 3.14, True, None, complex(4, 5))

# Print the tuple
print("Tuple with multiple data types:")
print(mixed_tuple)

# Optional: print the data type of each element
print("\nData types of elements in the tuple:")
for element in mixed_tuple:
    print(f"{element} is of type {type(element)}")
