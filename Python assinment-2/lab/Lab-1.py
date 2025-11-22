#Write a Python program to create a list with elements of multiple data types (integers,
#strings, floats, etc.).

# Create a list with multiple data types
mixed_list = [42, "Hello, world!", 3.14, True, None, complex(2, 3)]

# Print the list
print("List with multiple data types:")
print(mixed_list)

# Optional: print the data type of each element
print("\nData types of elements in the list:")
for element in mixed_list:
    print(f"{element} is of type {type(element)}")
