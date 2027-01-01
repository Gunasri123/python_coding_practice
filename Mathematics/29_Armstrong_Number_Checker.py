"""
Write a program to check if a given number is an Armstrong number
(equal to the sum of its digits, each raised to the power of the number of digits).

Example 1
Input
153
Output
YES
1^3 + 5^3 + 3^3 = 153

Example 2
Input
123
Output
NO
"""
#n = int(input())
n = 9324
# Write your solution here
newNum = 0
num = n
count = len(str(n))
while n > 0:
    rem = n % 10
    newNum = newNum + (rem ** count)
    n = n // 10
if newNum == num:
    print("YES")
else:
    print("NO")
