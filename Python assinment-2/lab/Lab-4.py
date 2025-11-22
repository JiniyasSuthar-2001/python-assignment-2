#Write a Python program to remove elements from a list using pop() and remove().


# Initialize a list
my_list = [10, 20, 30, 40, 50, 20]

print("Original list:", my_list)

# Remove element at a specific index using pop() (default removes last element)
popped_element = my_list.pop(2)  # removes element at index 2 (30)
print("After pop(2):", my_list)
print("Popped element:", popped_element)

# Remove the last element using pop() without index
last_element = my_list.pop()
print("After pop():", my_list)
print("Last popped element:", last_element)

# Remove first occurrence of a value using remove()
my_list.remove(20)  # removes first 20 found
print("After remove(20):", my_list)

# Trying to remove an element not in the list raises ValueError
# Uncomment to test:
# my_list.remove(100)  # raises ValueError

