# Define the Company class
class Company:
    # Nested Employee class inside Company
    class Employee:
        def __init__(self, name, position):
            self.name = name           # Store employee's name
            self.position = position   # Store employee's position
            
        def get_details(self):
            # Return employee details as a string (e.g., "Eugene Manager")
            return f"{self.name} {self.position}"

    def __init__(self, company_name):
        self.company_name = company_name   # Store company name
        self.employees = []                # Initialize an empty list of employees
        
    def add_employee(self, name, position):
        # Create a new Employee object and add it to the list
        new_employee = self.Employee(name, position)
        self.employees.append(new_employee)
        
    def list_employees(self):
        # Return a list of employee details for all employees in the company
        return [employee.get_details() for employee in self.employees]
    

# Create first company (Krusty Krab) instance
company1 = Company("Krusty Krab")

# Create second company (also Krusty Krab, but separate object)
company2 = Company("Krusty Krab")   
 
# Add employees to company1
company1.add_employee("Eugene", "Manager")
company1.add_employee("Darryll", "Cook")  
company1.add_employee("Celeine", "Cashier")

# Add employees to company2
company2.add_employee("Karren", "Manager")
company2.add_employee("Jose", "Assistant")  # Fixed typo "Assitant" -> "Assistant"
company2.add_employee("Sheldon", "Cashier")

# Print employees from company2
for employee in company2.list_employees():
    print(employee)
