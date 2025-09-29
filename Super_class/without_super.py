#Without Super class
# Child classes
class Circle():
    def __init__(self, color, is_filled, radius):
        self.color = color
        self.is_filled = is_filled
        self.radius = radius
        
class Square():
    def __init__(self, color, is_filled, width):
        self.color = color
        self.is_filled = is_filled
        self.width = width 
        
class Triangle():
    def __init__(self, color, is_filled, width, height):
        self.color = color
        self.is_filled = is_filled
        self.width = width 
        self.height = height 
        
# Creating Objects
circle = Circle(color="red", is_filled=True, radius=5)
square = Square(color="blue", is_filled=False, width=6)
triangle = Triangle(color="yellow", is_filled=True, width=6, height=8)
        
print(f"The color of this circle is {circle.color}")
print(f"Is this filled? {circle.is_filled}")
print(f"The radius of this circle is {circle.radius} cm\n")   

print(f"The color of this square is {square.color}")
print(f"Is this filled? {square.is_filled}")
print(f"The width of this square is {square.width} cm\n")     

print(f"The color of this triangle is {triangle.color}")
print(f"Is this filled? {triangle.is_filled}")
print(f"The width of this triangle is {triangle.width} cm")  
print(f"The height of this triangle is {triangle.height} cm")
