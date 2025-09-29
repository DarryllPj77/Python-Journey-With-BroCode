# PyQt5 Introduction
# This program creates a simple GUI window using PyQt5.

import sys   # Provides access to system-specific parameters and functions
from PyQt5.QtWidgets import QApplication, QMainWindow   # Import main PyQt5 classes for GUI
from PyQt5.QtGui import QIcon   # For setting a window icon


# Create a custom main window class
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()   # Call the constructor of QMainWindow (parent class)
        
        # Set the title of the window
        self.setWindowTitle("My First GUI")
        
        # Set window position (x=700, y=200) and size (width=500, height=500)
        self.setGeometry(700, 200, 500, 500)
        
        # Set an icon for the window (make sure "hamster.jpg" exists in your directory)
        self.setWindowIcon(QIcon("hamster.jpg"))
        

# Main function that runs the application
def main():
    app = QApplication(sys.argv)   # Create the application object (handles GUI loop)
    
    window = MainWindow()   # Create an instance of MainWindow
    window.show()           # Display the window
    
    sys.exit(app.exec_())   # Start the event loop, exit when the window is closed


# Run the program only if executed directly (not imported as a module)
if __name__ == "__main__":
    main()
