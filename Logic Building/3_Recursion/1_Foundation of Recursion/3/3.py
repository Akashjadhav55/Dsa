# Q3: Print only even numbers from 1 to n recursively.
# Input: An integer n
# Output: Even numbers from 1 to n

def print_even(n):
    if n == 0:
        return

    print_even(n-1)

    if n % 2 == 0:
        print(n, end=" ")
    # What condition should we write here?
    # When should we print n?

print_even(6)

# def test(n):
#     if n == 0:
#         return 100

#     x = test(n-1)

#     print(n , x , "after fn")
#     return n
# test(5)




'''
Examples ---->  

Smallest ---> n=1


smallest kaise kare -----> n-1  





'''