#Python Reading File for (.txt, .json, .csv)

#Existing Files
#Output.txt"
#Employee.txt
#Employee.json
#Employee.csv

import json
import csv

file_path = "File Handling\\Output Files Folder\\Employee.csv" #Relative Path

try:
    with open(file_path, "r") as file:
        #content = file.read() #For reading a txt file
        #content = json.load(file) #For reading a json file
        
        # Accessing to read csv file
        content = csv.reader(file)
        for line in content:
            print(line[1])
            
        # Accessing the Employee1.json
        #print(content["name"])
        
        # Accessing the Employee2.json
        #print("\nThird employee is:", content[0]["name"], "-", content[0]["job"])
        
        
        
except FileNotFoundError:
    print("The File was not found!")
except PermissionError:
    print("You don't have permission to read this file")