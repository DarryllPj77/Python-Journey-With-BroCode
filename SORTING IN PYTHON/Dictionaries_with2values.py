# Dictionary with multiple values per key using tuples
fruits = {
    "banana": (105, 14),     # (calories, sugar)
    "orange": (73, 12),
    "apple": (72, 19),
    "coconut": (354, 15)
}

# Accessing values
print("Banana calories:", fruits["banana"][0])
print("Banana sugar:", fruits["banana"][1])


fruits = {
    "banana": [105, 14],
    "orange": [73, 12],
    "apple": [72, 19],
    "coconut": [354, 15]
}

# You can update values easily
fruits["apple"][1] = 20
print(fruits)
