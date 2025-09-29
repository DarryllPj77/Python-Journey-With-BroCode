# Python File Detection

import os   # Import the OS module (used for file/directory operations)

# Define both paths (one relative, one absolute)
relative_path = "stuff/test.txt"                      # Example relative path
absolute_path = "C:/Users/PAJAGANAS/OneDrive/Desktop" # Example absolute path

# Define a function to check if the path exists and what it is
def check_path(file_path):
    # First: check if the path exists
    if os.path.exists(file_path):
        print(f"The location '{file_path}' exists")
        
        # If it exists, check if it’s a file
        if os.path.isfile(file_path):
            print("→ That is a file\n")
        
        # Or check if it’s a directory/folder
        elif os.path.isdir(file_path):
            print("→ That is a directory\n")
    
    # If path does not exist, print this message
    else:
        print(f"The location '{file_path}' does not exist\n")


# Call the function for both paths
check_path(relative_path)   # Check the relative path
check_path(absolute_path)   # Check the absolute path
