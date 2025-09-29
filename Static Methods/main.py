# Static methods = A method that belongs to the class rather than any specific instance (object)
#                  They are usually used for general utility/helper functions that
#                  don't depend on instance attributes.

# Instance methods = Best for operations related to a specific object (instance of the class).
# Static methods   = Best for operations or utility functions that apply generally 
#                    and don't need access to instance or class-level data.

class Employee:
    def __init__(self, name, position):
        # Initialize the employee with a name and position
        self.name = name
        self.posistion = position   # Typo: "posistion" (should be "position")
    
    def get_info(self):
        # Instance method: returns info about this particular employee
        return f"{self.name} = {self.posistion}"

    @staticmethod
    def is_valid_position(position):
        # Static method: checks if the given position is valid
        valid_position = ["Manager", "Cashier", "Cook", "Janitor"]
        return position in valid_position
    
    
# Create Employee objects (instances)
employee1 = Employee("Eugene", "Manager")
employee2 = Employee("Duterte", "Cashier")
employee3 = Employee("Sarah", "Cook")

# Checking if a position is valid using the static method
print(Employee.is_valid_position("Cook"))             # True (Cook is valid)
print(Employee.is_valid_position("Rocket Scientist")) # False (not in the valid list)

# Getting info for each employee using the instance method
print(employee1.get_info())  # Output: Eugene = Manager
print(employee2.get_info())  # Output: Duterte = Cashier
print(employee3.get_info())  # Output: Sarah = Cook
