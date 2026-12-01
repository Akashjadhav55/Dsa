# Q4: Print only odd numbers from 1 to n recursively.
# Input: An integer n
# Output: Odd numbers from 1 to n

def print_odd(i, n):
    if n == 0:
        return

    print_odd(i, n-1)
    

print_odd(1, n)
