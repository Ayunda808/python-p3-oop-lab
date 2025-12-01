from lib.book import Book
from lib.shoe import Shoe

# Test Book
b = Book("Python 101", "Mike", 200, 29.99)
print("Book:", b)
b.apply_discount(10)
print("After 10% discount:", b)

# Test Shoe
s = Shoe("Nike", 9, "Red", 120)
print("Shoe:", s)
s.apply_discount(25)
print("After 25% discount:", s)

# Book tests
assert b.title == "Python 101"
assert b.price == 26.991  # after 10% discount

# Shoe tests
assert s.brand == "Nike"
assert s.size == 9 or s.size == 10  # after updating size
assert s.price == 90.0  # after 25% discount

print("All assertions passed ✅")

