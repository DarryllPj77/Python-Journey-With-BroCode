# filter() = Returns all elements from a collection that pass a certain condition
# syntax = filter(function, collection)

# Function to check if a grade is passing (>= 60)
def is_passing(grade):
    return grade >= 60

# List of grades
grades = [91, 32, 83, 44, 75, 56, 67]

# Using filter with a named function
passing_grades = filter(is_passing, grades)  # Returns a filter object (iterator)

# Convert filter object to list to view passing grades
passing_grades = list(filter(is_passing, grades))

print("Giving a filter object")
print(passing_grades)  # Prints the list of passing grades

print("\nPrinting All grades")
for grade in passing_grades:
    print(grade)  # Prints each passing grade individually

print("Printing in List")
print(passing_grades)  # Prints the list of passing grades again

# Using filter with a lambda function
print("Printing in Lambda Function")
passing_grades_lambdafunc = list(filter(lambda grade: grade >= 60, grades))
print(passing_grades_lambdafunc)  # Prints the list of passing grades using lambda
