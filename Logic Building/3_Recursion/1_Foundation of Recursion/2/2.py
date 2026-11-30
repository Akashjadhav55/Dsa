# Q2: Print numbers from n down to 1 using recursion.
# Input: An integer n
# Output: Numbers n to 1

# def print_n_to_1(n):
#     if n == 0:
#         return
#     print(n, end=" ")
#     print_n_to_1(n - 1)

# n = int(input())
# print_n_to_1(n)



num = [3, 1, 4, 1 ]
n = len(num)

def sum(num,n):
    if n == 0:
        return 0;
    return num[n-1] + sum(num,n-1)


print(sum(num, n))

'''

sum(1)
    return sum(0) 
sum(2)
    return sum(1) + 3    return 0 + 3
sum(3)
    return sum(2) + 1      return 3 + 1
sum(4)
    return sum(3) + 4    return 4 + 4
sum(5)
    return sum(4) + 1    return 8 + 1

'''



# EXAMPLE - []-->0, [3]-->3, [3,1]--->4, [3,1,4]--->8, [3,1,4,1]--->9
#
#  Smallest - [] --> 0
# 
# Smaller - 
# 
# Recursive - 