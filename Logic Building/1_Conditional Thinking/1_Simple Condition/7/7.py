# Q7: Take three numbers and print the largest.
# Input: Three integers
# Output: The largest number

# Write your solution here


num1 = int(input("Enter first number: "))
num2 = int(input("enter second number: "))
num3 = int(input("Enter third number: "))

largest = 0

if num1 >= num2 and num1 >= num3:
    largest = num1
elif num2 >= num1 and num2 >= num3:
    largest = num2
else:
    largest = num3

print("The largest number is:", largest)




