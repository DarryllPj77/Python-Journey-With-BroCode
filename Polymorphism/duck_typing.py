class Animal:
    # Base class with a common attribute
    alive = True

# Subclass Dog inheriting from Animal
class Dog(Animal):
    def speak(self):
        print("WOOF!")

# Subclass Cat inheriting from Animal
class Cat(Animal):
    def speak(self):
        print("MEOW!")

# Class unrelated to Animal and has no 'speak' method
# class Car1:
#     def horn(self):
#         print("HONK!")
    
    #alive = False

# Class unrelated to Animal but defines 'speak' method
class Car2:
    def speak(self):
        print("HONK!")
    alive = False
    
# Create a list of objects from different classes
animals = [Dog(), Cat(), Car2()]        

# Iterate through each object in the list
for animal in animals:
        animal.speak()
        print(animal.alive)


# print(Dog().__class__.__name__) #prints 'Dog'
# #It stores the name of the class as a string.

# #For Exception Handling
# for animal in animals:
#     try:
#         # Try to call the 'speak' method
#         animal.speak()
#         print(animal.alive)
#     except AttributeError:
#         # If 'speak' method is missing, handle the error
#         print(f"{animal.__class__.__name__} has no 'speak' method")