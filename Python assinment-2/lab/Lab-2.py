#Write a Python program to access elements at different index positions


# Sample list with different data types
sample_list = [10, "Python", 3.14, True, "Django", 42]

# Access elements using positive indices
print("Element at index 0:", sample_list[0])  # First element
print("Element at index 2:", sample_list[2])  # Third element

# Access elements using negative indices
print("Element at index -1:", sample_list[-1])  # Last element
print("Element at index -3:", sample_list[-3])  # Third last element

# Access a range (slice) of elements
print("Elements from index 1 to 3:", sample_list[1:4])  # Index 1,2,3

# Accessing single element after slicing
print("Element at index 4:", sample_list[4])
