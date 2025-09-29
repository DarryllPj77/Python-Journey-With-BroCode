# map(function, collection) = Applies a given function to all items in a collection

# Function to convert Celsius to Fahrenheit
def c_to_f(temp):
    return (temp * 9/5) + 32

# List of temperatures in Celsius
celsius_temps = [0.0, 10.0, 20.0, 30.0, 40.0, 50.0]

# Mapping using the named function
farenheit_temps = map(c_to_f, celsius_temps)  # map returns a map object (iterator)
print("Using Mapping")
for temp in celsius_temps:
    print(temp)  # Prints original Celsius temperatures

# Convert map object to list to view Fahrenheit temperatures
farenheit_temps = list(map(c_to_f, celsius_temps))
print("\nPrinting in List")
print(farenheit_temps)  # Prints Fahrenheit temperatures as a list

# Mapping using a lambda function (anonymous function)
print("\nPrinting using lambda function")
farenheit_temps1 = list(map(lambda temp: (temp * 9/5) + 32, celsius_temps))
print(farenheit_temps1)  # Prints Fahrenheit temperatures calculated using lambda
