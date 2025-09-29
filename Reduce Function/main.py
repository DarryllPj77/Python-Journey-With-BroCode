## reduce() = Applies a function cumulatively to the items of a collection
# It reduces the collection to a single value
# Syntax: reduce(function, collection)

from functools import reduce  # Import reduce from functools module

# Function to add two numbers
def add(x, y):
    return x + y

# List of prices
prices = [19.99, 1.00, 5.75, 12.99, 10.99]

# Using reduce with a named function
total = reduce(add, prices)  # Adds all elements cumulatively: ((((19.99+1)+5.75)+12.99)+10.99)

print(f"${total}")  # Prints the total sum

# Using reduce with a lambda function
print("\nUsing Lambda function")
total1 = reduce(lambda x, y: x + y , prices)  # Same operation but using a lambda
print(f"${total1}")  # Prints the total sum

#
#
#

from functools import reduce

def add(x, y):
    return x + y

prices = [19.99, 1.00, 5.75, 12.99, 10.99]

total = reduce(add, prices)

print(f"${total}")

print("\nUsing Lambda function")
total1 = reduce(lambda x, y: x + y , prices)
print(f"${total1}")