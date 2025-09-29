# SORTING IN PYTHON
#
#-----------------OBJECTS----------------

# Define a class 'Fruit' with name and calories
class Fruit:
    def __init__(self, name, calories):
        self.name = name        # store fruit name
        self.calories = calories  # store fruit calories

    # Representation of the object when printed
    def __repr__(self):
        return f"{self.name}: {self.calories}"


# Create a list of Fruit objects
fruits = [
    Fruit("Banana", 105),
    Fruit("Apple", 105),
    Fruit("Orange", 105),
    Fruit("Coconut", 105)
]

# Print the list of fruit objects
print("Original list of fruits:", fruits)

# Example 1: Sort fruits alphabetically by name
fruits_by_name = sorted(fruits, key=lambda f: f.name)
print("Sorted by name:", fruits_by_name)

# Example 2: Sort fruits by calories (ascending)
fruits_by_calories = sorted(fruits, key=lambda f: f.calories)
print("Sorted by calories:", fruits_by_calories)

# Example 3: Sort by name in descending order
fruits_by_name_desc = sorted(fruits, key=lambda f: f.name, reverse=True)
print("Sorted by name (descending):", fruits_by_name_desc)
