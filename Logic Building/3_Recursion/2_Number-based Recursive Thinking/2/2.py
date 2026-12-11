# Q2: Reverse a number recursively.
# Input: An integer
# Output: Reversed number

def reverse_number(n):
    if n == 0:
        return 
    print(n % 10, end="")
    reverse_number(n // 10)
   

n = int(input())
print(reverse_number(n))


