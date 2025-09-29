# Property = A decorator used to define a method as a property (accessed like an attribute)
#            Benefits: 
#              - Add logic when reading (getter), writing (setter), or deleting (deleter)
#              - Cleaner syntax compared to calling explicit methods
#              - Encapsulates validation while still looking like normal attributes

class Rectangle:
    def __init__(self, width, height):
        # Private attributes (with underscore to signal "internal use")
        self._width = width
        self._height = height

    # --------------------
    # GETTER METHODS
    # --------------------
    @property
    def width(self):
        # Return width formatted with 1 decimal place + "cm"
        return f"{self._width:.1f}cm"
    
    @property
    def height(self):
        # Return height formatted with 1 decimal place + "cm"
        return f"{self._height:.1f}cm"

    # --------------------
    # SETTER METHODS
    # --------------------
    @width.setter
    def width(self, new_width):
        # Validation: width must be positive
        if new_width > 0:
            self._width = new_width
        else:
            print("Width must be greater than zero")

    @height.setter
    def height(self, new_height):
        # Validation: height must be positive
        if new_height > 0:
            self._height = new_height
        else:
            print("Height must be greater than zero")

    # --------------------
    # DELETER METHODS
    # --------------------
    @width.deleter
    def width(self):
        # Deletes the underlying _width attribute
        del self._width
        print("Has been deleted")
        
    @height.deleter
    def height(self):
        # Deletes the underlying _height attribute
        del self._height
        print("Has been deleted")    
        

# --------------------
# USAGE
# --------------------
rectangle = Rectangle(3, 4)

# Try setting width to -1 (invalid → error message, _width stays unchanged)
rectangle.width = -1     

# Set height to 6 (valid → updates _height)
rectangle.height = 6     

# Access properties (getters called here)
print(rectangle.width)   # "3.0cm"  (unchanged, since -1 was rejected)
print(rectangle.height)  # "6.0cm"  (updated successfully)

# Delete both properties
del rectangle.width      # removes _width, prints "Has been deleted"
del rectangle.height     # removes _height, prints "Has been deleted"

# Try to access them again (⚠️ will raise AttributeError because _width and _height are deleted)
print(rectangle.width)   # ERROR: '_width' no longer exists
print(rectangle.height)  # ERROR: '_height' no longer exists
