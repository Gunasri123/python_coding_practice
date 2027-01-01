"""
Write a program to find the sum of the digits of a given number.

Example 1
Input
1234
Output
10

Example 2
Input
905
Output
14
"""
#n = int(input())
n = 905
# Write your solution here

total = 0
rem = 0
while n > 0:
    rem = n % 10
    total = total + rem
    n = n // 10
print(total)
