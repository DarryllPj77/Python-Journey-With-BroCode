from car import Car

car1 = Car("Mustang", 2024, "red", False)
car2 = Car("Corvette", 2026, "blue", True)
car3 = Car("Charger", 2027, "yellow", True)

print(car3.model)
print(car3.year)
print(car3.color)
print(car3.for_sale)


car1.drive()
car1.stop()
