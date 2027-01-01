"""
Write a program to check if a given number is a power of two
(1, 2, 4, 8, 16 and so on).

Example 1
Input
16
Output
YES

Example 2
Input
18
Output
NO
"""
#n = int(input())
n = 20
# Write your solution here
while n > 0 and n % 2 == 0:    
    n = n // 2

if n == 1:                     
    print("YES")
else:
    print("NO")
