
import json
import csv

employees = [["Name", "Age", "Job"],
             ["Employee1", "32", "Cook"],
             ["Employee2", "25", "Cashier"],
             ["Employee3", "26", "Guard"],
             ["Employee4", "21", "Manager"]]


# Save location
file_path = "File Handling\\Output Files Folder\\Employee.csv" #relative Path

try:
    # Use "w" (write mode) instead of "a" (append) for valid JSON
    with open(file_path, "w", newline ="") as file:
        writer = csv.writer(file)
        for row in employees:
            writer.writerow(row)
        print(f"Csv file '{file_path}' was created")
except FileExistsError:
    print("That File already exists")