#Lambda Function = A small anonymous function for a one time use (throw away function)
#                  They take any number of arguments, but have only 1 expression
#                  Helps keep the namespace clean and is useful with higher order function
#                  'sort()','map()','filter()','reduce()',
#                  Lambda parameters: expression

# Lambda functions
double = lambda x: x * 2
add = lambda x, y: x + y
max_value = lambda x, y: x if x > y else y
min_value = lambda x, y: x if x < y else y
full_name = lambda first, last: first + " " + last
is_even = lambda x: x % 2 == 0
age_check = lambda age: True if age >= 18 else False
add1 = lambda x, y, z: x + y + z

# Example calls with outputs
print("double(2) =", double(2))            # 4
print("add(2, 5) =", add(2, 5))            # 7
print("add1(2, 5, 3) =", add1(2, 5, 3))    # 10

print("max_value(3, 7) =", max_value(3, 7))  # 7 (since 7 > 3)
print("min_value(3, 7) =", min_value(3, 7))  # 3 (since 3 < 7)
print("full_name('John', 'Doe') =", full_name('John', 'Doe'))  # "John Doe"
print("is_even(4) =", is_even(4))          # True (4 is even)
print("is_even(5) =", is_even(5))          # False (5 is odd)
print("age_check(20) =", age_check(20))    # True (20 >= 18)
print("age_check(16) =", age_check(16))    # False (16 < 18)


