import sys

a = [1,2,3]
print(f"address of a: {id(a)}")
print(f"address of a[0]: {id(a[0])}")
print(f"address of a[1]: {id(a[1])}")
print(f"address of a[2]: {id(a[2])}")
print(f"system memory size of a: {sys.getsizeof(a)}")
print(f"Ref count for a : {sys.getrefcount(a) - 1}")

b=a
print(f"address of a: {id(a)}")
print(f"address of b: {id(b)}")
print("same objest  : {a is b}")
print(f"system memory size of a: {sys.getsizeof(a)}")
print(f"Ref count for a : {sys.getrefcount(a) - 1}")


c=a
print(f"address of a: {id(a)}")
print(f"address of c: {id(c)}")
print(f"Ref count for a : {sys.getrefcount(a) - 1}")


del b
print(f"Ref count for a : {sys.getrefcount(a) - 1}")

del c
print(f"Ref count for a : {sys.getrefcount(a) - 1}")

del a