# ---------------------------
# Parent class / Super class
# ---------------------------
class Shape:
    def __init__(self, color, is_filled):
        # Common attributes for all shapes
        self.color = color
        self.is_filled = is_filled

    # Base method (can be overridden by children)
    def describe(self):
        print(f"It is {self.color} and {'filled' if self.is_filled else 'not filled'}")


# ---------------------------
# Child class: Circle
# ---------------------------
class Circle(Shape):
    def __init__(self, color, is_filled, radius):
        # Reuse parent constructor for color + is_filled
        super().__init__(color, is_filled)
        # Unique attribute for circle
        self.radius = radius

    # ✅ Method overriding
    def describe(self):
        # Circle-specific functionality
        print(f"It is a circle with an area of {3.14 * self.radius * self.radius} cm^2")
        # Extend functionality by also calling parent method
        super().describe()


# ---------------------------
# Child class: Square
# ---------------------------
class Square(Shape):
    def __init__(self, color, is_filled, width):
        super().__init__(color, is_filled)
        self.width = width

    # ✅ Method overriding
    def describe(self):
        # Square-specific functionality
        print(f"It is a square with an area of {self.width * self.width} cm^2")
        # Call parent method to reuse description
        super().describe()


# ---------------------------
# Child class: Triangle
# ---------------------------
class Triangle(Shape):
    def __init__(self, color, is_filled, width, height):
        super().__init__(color, is_filled)
        self.width = width
        self.height = height

    # ✅ Method overriding
    def describe(self):
        # Triangle-specific functionality
        print(f"It is a triangle with an area of {self.width * self.height / 2} cm^2")
        # Call parent method
        super().describe()


# ---------------------------
# Creating Objects
# ---------------------------
circle = Circle(color="red", is_filled=True, radius=5)
square = Square(color="blue", is_filled=False, width=6)
triangle = Triangle(color="yellow", is_filled=True, width=7, height=8)

# ---------------------------
# Accessing Attributes Directly
# ---------------------------
print(f"The color of this circle is {circle.color}")
print(f"Is this filled? {circle.is_filled}")
print(f"The radius of this circle is {circle.radius} cm\n")

print(f"The color of this square is {square.color}")
print(f"Is this filled? {square.is_filled}")
print(f"The width of this square is {square.width} cm\n")

print(f"The color of this triangle is {triangle.color}")
print(f"Is this filled? {triangle.is_filled}")
print(f"The width of this triangle is {triangle.width} cm")
print(f"The height of this triangle is {triangle.height} cm\n")

# ---------------------------
# Using describe() methods
# ---------------------------
print("# Using the describe methods")
circle.describe()    # Uses Circle’s overridden version + parent
square.describe()    # Uses Square’s overridden version + parent
triangle.describe()  # Uses Triangle’s overridden version + parent

print("\n# Using the describe method inside the circle")
circle.describe()

print("\n# Using the describe method inside the square")
square.describe()

print("\n# Using the describe method inside the triangle")
triangle.describe()


'''
🔎 Key Points (with your code)

super().__init__ → avoids repeating color and is_filled in every child class.

Method overriding → each child has its own describe() method.

Circle: calculates area of a circle.

Square: calculates area of a square.

Triangle: calculates area of a triangle.

super().describe() inside child methods → extends the parent’s functionality, so you don’t lose the basic description (color + is_filled).
'''