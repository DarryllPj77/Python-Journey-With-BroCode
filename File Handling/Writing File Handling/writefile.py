# Python writing files (.txt, .json, .csv)

txt_data = "I like Hotdog!"

file_path = "File Handling\\Output Files Folder\\Output.txt" #relative Path

try:
    with open(file_path, "a") as file:
        file.write("\n" + txt_data)
        print(f"Txt file '{file_path}' was created")
except FileExistsError:
    print("That File is Already Exist")        