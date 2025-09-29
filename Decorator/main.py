#Decorator = A function that extends the behavior of another function
#            w/o modifying the base function
#            Pass the base function as an argument to the decorator


# Decorator that adds sprinkles to the ice cream
def add_sprinkles(func):
    # Wrapper function to extend behavior of the base function
    def wrapper(*args, **kwargs):  # Accepts any arguments the base function might need
        print("You add sprinkles!")  # Extra behavior before calling the base function
        return func(*args, **kwargs)  # Call the original function with its arguments
    return wrapper  # Return the wrapper function

# Decorator that adds fudge to the ice cream
def add_fudge(func):
    # Wrapper function to extend behavior of the base function
    def wrapper(*args, **kwargs):  # Accepts any arguments the base function might need
        print("You add fudge!")  # Extra behavior before calling the base function
        return func(*args, **kwargs)  # Call the original function with its arguments
    return wrapper  # Return the wrapper function

# Apply decorators
# The order matters: get_ice_cream is first wrapped by add_fudge, then by add_sprinkles
@add_sprinkles
@add_fudge
def get_ice_cream(flavor):
    # Base function that prints the ice cream flavor
    print(f"Here is your {flavor} ice-cream")

# Call the decorated function
get_ice_cream("Vanilla")
