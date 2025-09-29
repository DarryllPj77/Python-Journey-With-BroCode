# PyQt5 Introduction - Adding Labels and Styling

import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel   # QLabel = for displaying text/images
from PyQt5.QtGui import QFont   # To customize fonts
from PyQt5.QtCore import Qt     # For alignment options


# Create a custom Main Window
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()   # Call QMainWindow constructor
        
        # Window title and size/position
        self.setWindowTitle("My First GUI")
        self.setGeometry(700, 300, 500, 500)   # (x=700, y=300, width=500, height=500)
        
        # Create a label widget (child of MainWindow)
        label = QLabel("Hello", self)   # Display the text "Hello"
        label.setFont(QFont("Arial", 30))   # Set font family and size
        label.setGeometry(0, 0, 500, 100)   # (x=0, y=0, width=500, height=100)

        # Customize text style and background using CSS
        label.setStyleSheet(
            "color: #64b2ed;"             # Text color (hex value = light blue)
            "background-color: #d9bcf7;"  # Background color (light purple)
            "font-weight: bold;"          # Bold text
            "font-style: italic;"         # Italic text
            "text-decoration: underline;" # Underlined text
        )
        
        # Alignment options (uncomment to try different alignments)
        # label.setAlignment(Qt.AlignTop)       # Vertically Top
        # label.setAlignment(Qt.AlignBottom)    # Vertically Bottom
        # label.setAlignment(Qt.AlignVCenter)   # Vertically Center
        
        # label.setAlignment(Qt.AlignRight)     # Horizontally Right
        # label.setAlignment(Qt.AlignHCenter)   # Horizontally Center
        # label.setAlignment(Qt.AlignLeft)      # Horizontally Left
        
        # label.setAlignment(Qt.AlignHCenter | Qt.AlignTop)    # Horizontally Center + Vertically Top
        # label.setAlignment(Qt.AlignHCenter | Qt.AlignBottom) # Horizontally Center + Vertically Bottom
        # label.setAlignment(Qt.AlignHCenter | Qt.AlignVCenter)# Full Center (both directions)
        
        label.setAlignment(Qt.AlignCenter)   # Final setting: Center horizontally + vertically


# Main function to launch the application
def main():
    app = QApplication(sys.argv)   # Create application object
    window = MainWindow()          # Create instance of MainWindow
    window.show()                  # Show the window
    sys.exit(app.exec_())          # Start the application loop


# Run the program if executed directly
if __name__ == "__main__":
    main()
