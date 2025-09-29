#
# -------- LISTS DEMONSTRATION --------
# In Python, lists are ordered collections that can hold multiple items.
# They support various operations like printing, sorting, and reversing.
# - .sort() arranges the list in ascending (default) or descending order.
# - Works for both strings (alphabetical order) and numbers (numeric order).
# - Sorting modifies the list in place.
#
# Example: Sorting fruits (strings) and numbers (integers).
#

# Define a list of fruits (strings)
fruits = ["banana", "orange", "apple", "coconut"]

print("Print in list")
print(fruits)  # Prints the list in original order

# Sorting a list of strings
print("List in sorting")
fruits.sort()  # Sorts the list alphabetically (ascending)
print(fruits)  # ['apple', 'banana', 'coconut', 'orange']

fruits.sort(reverse=True)  # Sorts the list in reverse alphabetical order (descending)
print(fruits)  # ['orange', 'coconut', 'banana', 'apple']

# Sorting a list of numbers
print("If the list is Number")
num = [3, 1, 4, 2, 5]  
print(type(num))  # Prints the type (<class 'list'>)
print(num)        # Prints original unsorted list

num.sort()        # Sorts numbers in ascending order
print(num)        # [1, 2, 3, 4, 5]

num.sort(reverse=True)  # Sorts numbers in descending order
print(num)              # [5, 4, 3, 2, 1]
