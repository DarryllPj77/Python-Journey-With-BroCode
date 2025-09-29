fruits = {"banana": 105, 
          "orange": 73, 
          "apple": 72, 
          "coconut": 354}

# Example 1: Sort dictionary by keys (alphabetically, ascending)
fruits1 = sorted(fruits)
print("Example 1:", fruits1)
# Output -> ['apple', 'banana', 'coconut', 'orange']


# Example 2: Sort dictionary items by keys and convert back to dict (ascending order)
fruits2 = dict(sorted(fruits.items()))
print("Example 2:", fruits2)
# Output -> {'apple': 72, 'banana': 105, 'coconut': 354, 'orange': 73}


# Example 3: Sort dictionary items by keys in descending order
fruits3 = dict(sorted(fruits.items(), key=lambda item: item[0], reverse=True))
print("Example 3:", fruits3)
# Output -> {'orange': 73, 'coconut': 354, 'banana': 105, 'apple': 72}


# Example 4: Sort dictionary items by values (calories) in descending order
fruits4 = dict(sorted(fruits.items(), key=lambda item: item[1], reverse=True))
print("Example 4:", fruits4)
# Output -> {'coconut': 354, 'banana': 105, 'orange': 73, 'apple': 72}


# Example 5: Sort dictionary items by values (calories) in ascending order
fruits5 = dict(sorted(fruits.items(), key=lambda item: item[1]))
print("Example 5:", fruits5)
# Output -> {'apple': 72, 'orange': 73, 'banana': 105, 'coconut': 354}

