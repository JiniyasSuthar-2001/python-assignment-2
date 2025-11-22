#Write a Python program to generate random numbers using the random module.


import random

# Generate a random integer between 1 and 100 (inclusive)
rand_int = random.randint(1, 100)
print(f"Random integer between 1 and 100: {rand_int}")

# Generate a random floating-point number between 0 and 1
rand_float = random.random()
print(f"Random float between 0 and 1: {rand_float}")

# Generate a random floating-point number within a range, e.g., 10.5 to 20.5
rand_uniform = random.uniform(10.5, 20.5)
print(f"Random float between 10.5 and 20.5: {rand_uniform}")

# Choose a random element from a list
sample_list = ['apple', 'banana', 'cherry', 'date']
rand_choice = random.choice(sample_list)
print(f"Random choice from list: {rand_choice}")
