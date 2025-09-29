

from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def go(self):   
        pass

    @abstractmethod
    def stop(self):
        pass

#vehicle = Vehicle()  # This will raise an error because Vehicle is abstract and cannot be instantiated.

class Car(Vehicle):
    def go(self):   
            print("The car is moving.")
        
    def stop(self):
            print("The car has stopped.")
        
car = Car()  # This is valid as Car implements all abstract methods of Vehicle.

car.go()   # Output: The car is moving.
car.stop()  # Output: The car has stopped.


class Motorcycle(Vehicle):
    def go(self):   
            print("The motorcycle is moving.")
        
    def stop(self):
            print("The motorcycle has stopped.")

motorcycle = Motorcycle()  # This is valid as Motorcycle implements all abstract methods of Vehicle.

motorcycle.go()   # Output: The motorcycle is moving.
motorcycle.stop()  # Output: The motorcycle has stopped.


class Boat(Vehicle):
    
    def go(self):
        print("The boat is sailing.")
    
    def stop(self):
        print("The boat has stopped.")

boat = Boat()  # This is valid as Boat implements all abstract methods of Vehicle.

boat.go()   # Output: The boat is sailing.
boat.stop()  # Output: The boat has stopped.