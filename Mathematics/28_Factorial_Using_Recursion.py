"""
Write a program to find the factorial of a given number using recursion
(a function that calls itself). The factorial of 0 is 1.

Example 1
Input
5
Output
120

Example 2
Input
0
Output
1
"""
#n = int(input())
n = 5
# Write your solution here
def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)
print(factorial(n))
