# A program to calculate the sum of the series n, n-2, n-4,........ until n<=0
# by using the approach of the recursive funtion which is the function thats calls it self within its body
# repeatedly to solve the complex problems

def sum(n):
    if n<=0:
        return 0 # Base case ( Act as the stop condition to prevent infinity recursion)
    else:
        return n + sum(n-2) # Recursive case
    
number = int(input("Enter the number: "))
print("Sum of the series:",sum(number))