# Q1: Print numbers from 1 to n using recursion.
# Input: An integer n
# Output: Numbers 1 to n


def print_1_to_n(n):
    if n == 0:
        return
    print_1_to_n(n - 1)
    print(n, end=" ")

print_1_to_n(5)


'''
        fx(0) 
            return 1
        fx(1) 
            return fx(1-1):0 = 1 
        fx(2) 
            return fx(2-1):1 = 2 

        fx(3) 
            return fx(3-1):2 = 3 

        fx(4) 
            return fx(4-1):3 = 4 

        fx(5) 
            return fx(5-1):4 = 5 

'''

# Examples ---->  n=0--->1, n=1--->2, n=2--->3, n=3--->4 n=4--->5      
# 
# Smallest ---->   n = 0 ---> 1
# 
# code ko Smaller kaise kare ----->   n-1
# 
# Recursive ---->    return n-1