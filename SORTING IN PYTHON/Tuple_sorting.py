#
# -------- TUPLES with SORTING --------
# Tuples are similar to lists but are immutable (cannot be modified directly).
# To "sort" a tuple, we must:
#   1. Use sorted() -> returns a NEW sorted list.
#   2. Convert that list back to a tuple (if we want to keep it as a tuple).
#
# Note: sorted() works on any iterable (list, tuple, string, etc.)
#

# Define a tuple of fruits
fruits = ("banana", "orange", "apple", "coconut")

# Sort tuple alphabetically (ascending)
fruits = tuple(sorted(fruits))  # Convert sorted list back to tuple
print(fruits)  # Output: ('apple', 'banana', 'coconut', 'orange')

# Sort tuple in reverse alphabetical order (descending)
fruits = tuple(sorted(fruits, reverse=True))
print(fruits)  # Output: ('orange', 'coconut', 'banana', 'apple')

print("Without parentheses:")
print(*fruits)  # Unpacks the tuple and prints items separated by spaces