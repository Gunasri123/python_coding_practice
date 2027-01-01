"""
Write a program to check if a given number is prime
(greater than 1 and divisible only by 1 and itself).

Example 1
Input
7
Output
YES

Example 2
Input
10
Output
NO
"""
#n = int(input())
n = 9
# Write your solution here
 

count = 0
for i in range(2, n):
    if n % i == 0:
        count = count + 1

if n > 1 and count == 0:
    print("YES")
else:
    print("NO")