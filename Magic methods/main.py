# Magic Methods = Also called Dunder methods (double underscore methods)
#                 Examples: __init__, __str__, __eq__, __lt__, __gt__, etc.
#                 They are automatically called by Python's built-in operations.
#                 They allow us to customize how objects behave when used with
#                 operators, comparisons, printing, indexing, etc.

class Book:
    
    def __init__(self, title, author, num_pages):
        # Called when a new Book object is created
        self.title = title
        self.author = author
        self.num_pages = num_pages
     
    # __str__ → Defines how the object is displayed when printed
    def __str__(self):
        return f"'{self.title}' by {self.author}"
    
    # __eq__ → Defines equality (==) between two Book objects
    def __eq__(self, other):
        return self.title == other.title and self.author == other.author
    
    # __lt__ → Defines "less than" (<) comparison based on number of pages
    def __lt__(self, other):
        return self.num_pages < other.num_pages
    
    # __gt__ → Defines "greater than" (>) comparison
    # ⚠️ Bug here: it should use ">" instead of "<"
    def __gt__(self, other):
        return self.num_pages > other.num_pages
    
    # __add__ → Defines "+" operator between two Book objects
    #           Here it adds the number of pages
    def __add__(self, other):
        return f"{self.num_pages + other.num_pages} pages"
    
    # __contains__ → Defines "in" operator to search keywords in title or author
    def __contains__(self, keyword):
        return keyword in self.title or keyword in self.author
    
    # __getitem__ → Allows dictionary-style access to object attributes
    def __getitem__(self, key):
        if key == "title":
            return self.title
        elif key == "author":
            return self.author
        elif key == "num_pages":
            return self.num_pages
        else:
            return f"Key {key} was not found"
        

# Create Book objects
book1 = Book("The Hoobit", "J.R.R. Tolkien", 310)
book2 = Book("The Hoobit", "J.R.R. Tolkien", 310)
book3 = Book("The Lion, the Witch and the Wardrobe", "C.S Lewis", 172)

# Demonstrating magic methods in action
print(book2)              # __str__ → "'The Hoobit' by J.R.R. Tolkien"
print(book1 == book2)     # __eq__ → True (same title & author)
print(book2 < book3)      # __lt__ → False (310 is not < 172)
print(book1 > book3)      # __gt__ → True (310 > 172)
print(book1 + book3)      # __add__ → "482 pages"
print("Lion" in book3)    # __contains__ → True (Lion in title)
print(book1['title'])     # __getitem__ → "The Hoobit"
print(book1['author'])    # __getitem__ → "J.R.R. Tolkien"
print(book1['num_pages']) # __getitem__ → 310
print(book1['audio'])     # __getitem__ → "Key audio was not found"
