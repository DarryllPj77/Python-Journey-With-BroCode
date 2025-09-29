# Class Variables in Python
# Class variables are shared among all instances of a class. 
# They are defined outside the constructor and allow you to share data among all objects created from that class.

class student:
    
    class_year = 2024
    num_students = 0
    
    def __init__(self, name, age):  #constractor
        self.name = name
        self.age = age
        student.num_students += 1
        
student1 = student("John", 20)
student2 = student("Jane", 22)
student3 = student("Jim", 21)


print(student1.name, student1.age)
print(student2.name, student2.age)
print(student1.class_year)
print(student3.name, student2.age)
print(student.num_students)

print(f"My graduating class of {student.class_year} has {student.num_students} students.")