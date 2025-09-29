import json

# Use a list of employee dictionaries
employees = [
    {"name": "Employee1", "age": 30, "job": "Cook"},
    {"name": "Employee2", "age": 25, "job": "Manager"},
    {"name": "Employee3", "age": 18, "job": "Cashier"},
    {"name": "Employee4", "age": 25, "job": "Waiter"},
    {"name": "Employee5", "age": 34, "job": "Guard"}
]

# Save location
file_path = "File Handling\\Output Files Folder\\Employee2.json" #relative Path

try:
    # Use "w" (write mode) instead of "a" (append) for valid JSON
    with open(file_path, "w") as file:
        json.dump(employees, file, indent=4)
        print(f"Json file '{file_path}' was created")
except FileExistsError:
    print("That File already exists")
