# Q4: Print only odd numbers from 1 to n recursively.
# Input: An integer n
# Output: Odd numbers from 1 to n

def print_odd(n):
    if n == 0:
        return

    print_odd(n-1)

    if n % 2 == 1:
        print(n, end=" ")

print_odd(5)
