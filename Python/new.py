a = 5
print(f"a = {a}, address: {id(a)}")

b = 3
print(f"b = {b}, address: {id(b)}")

# Both different values = different addresses
print(f"\nAre addresses same? {id(a) == id(b)}")

# Reassign a
a = 10
print(f"\nAfter a = 10:")
print(f"a = {a}, address: {id(a)}")  # new address
print(f"b = {b}, address: {id(b)}")  # unchanged

# Point b to same value as a
b = 10
print(f"\nAfter b = 10:")
print(f"a = {a}, address: {id(a)}")
print(f"b = {b}, address: {id(b)}")
print(f"Are addresses same? {id(a) == id(b)}")  # True, same object (integer cache)

# Large number - outside cache range
x = 1000
y = 1000
print(f"\nx = {x}, address: {id(x)}")
print(f"y = {y}, address: {id(y)}")
print(f"Are addresses same? {id(x) == id(y)}")  # May be False, outside cache
