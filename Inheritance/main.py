# Inheritance in Python
# Inheritance is a fundamental concept in object-oriented programming that allows a class to inherit attributes and methods from another class. 
# It helps with code reusability and extensibility.

class Animal:
    def __init__(self, name):
        self.name = name
        self.is_alive = True
        
    def eat(self):
        print(f"{self.name} is eating.")
        
    def sleep(self):
        print(f"{self.name} is sleeping.")
        
        
class Dog(Animal):
    pass

class Cat(Animal):
    pass

class Mouse(Animal):
    pass    

dog = Dog("Buddy")
cat = Cat("Whiskers")
mouse = Mouse("Jerry") 

print(dog.name) 
print(cat.name)
print(mouse.name)

mouse.eat()
mouse.sleep()

