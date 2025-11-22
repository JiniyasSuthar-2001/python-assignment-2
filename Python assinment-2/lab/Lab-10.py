#Write a Python program to access alternate values between index 1 and 5 in a tuple


# Define a sample tuple
sample_tuple = (10, 20, 30, 40, 50, 60, 70, 80)

# Access alternate values between index 1 and 5 (inclusive of 1, exclusive of 6)
alternate_values = sample_tuple[1:6:2]

# Print the alternate values
print("Alternate values between index 1 and 5:", alternate_values)
