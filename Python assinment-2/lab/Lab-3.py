#Write a Python program to add elements to a list using insert() and append()

# Initialize a list
my_list = [1, 2, 3, 4]

# Append an element at the end of the list
my_list.append(5)
print("After append(5):", my_list)

# Insert an element at index 1
my_list.insert(1, "inserted element")
print("After insert(1, 'inserted element'):", my_list)

# Insert an element at the beginning
my_list.insert(0, "start")
print("After insert(0, 'start'):", my_list)
