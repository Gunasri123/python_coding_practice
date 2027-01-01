"""
Write a program to check if a given number is a perfect number
(equal to the sum of its divisors, not counting the number itself).

Example 1
Input
28
Output
YES

Example 2
Input
12
Output
NO
"""
#n = int(input())
n = 12
# Write your solution here
newList = list()

for i in range(1, n):
    if n % i == 0:
        newList.append(i)
print(newList)
sum = 0

for i in newList:
    sum = sum + i

if sum == n:
    print("YES")
else:
    print("NO")
