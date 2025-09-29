

employees = ["Employee1", "Employee2","Employee3","Employee4","Employee5" ]

file_path = "File Handling\\Output Files Folder\\Employee.txt" #relative Path

try:
    with open(file_path, "a") as file:
        for employee in employees:
            file.write("\n" + employee)
        print(f"Txt file '{file_path}' was created")
except FileExistsError:
    print("That File is Already Exist")   