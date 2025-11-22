#Write a Python program to sort a list using both sort() and sorted()

# Initialize a list of numbers
numbers = [42, 15, 23, 8, 16, 4]

# Using sort() method (sorts the list in-place)
numbers.sort()
print("List after sort():", numbers)

# Initialize another unsorted list
numbers2 = [42, 15, 23, 8, 16, 4]

# Using sorted() function (returns a new sorted list)
sorted_numbers = sorted(numbers2)
print("Original list:", numbers2)
print("List returned by sorted():", sorted_numbers)
