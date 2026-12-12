# Q3: Check if a number is a palindrome using recursion.
# Input: An integer
# Output: "Palindrome" or "Not a Palindrome"

def is_palindrome(n, original, rev=0):
        if n == 0:
             return rev == original                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              
        return is_palindrome(n // 10, original,  rev * 10 + n%10)    #123, 12, 1, 0   #3, 2, 1, 0
n = int(input())
print(is_palindrome(n,n,0 ))
# if is_palindrome(n):
#     print("Palindrome")
# else:
#     print("Not a Palindrome")
