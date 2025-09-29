# ----------------- ITERATIVE VERSION -----------------
# This version uses a loop to "walk" through steps one by one.
# Each step is printed using a for loop.

# def walk(steps):
#     for step in range(1, steps + 1):    # loop from 1 up to 'steps'
#         print(f"You take step #{step}") # print the current step
#
# walk(3)  # Example call: prints 3 steps


# ----------------- RECURSIVE VERSION -----------------
# This version uses recursion (a function calling itself) instead of a loop.
def walk(steps):
    # Base case: if no steps remain, stop the recursion
    if steps == 0:
        return 
    
    # Recursive case: print the current step
    print(f"You take step #{steps}")
    
    # Call the function again with one less step
    walk(steps - 1)

# Call the recursive function with 500 steps
walk(500)
