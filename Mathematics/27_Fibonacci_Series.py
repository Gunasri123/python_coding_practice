"""
Write a program to print the first n numbers of the Fibonacci series.
The series starts with 0 and 1, and each next number is the sum of the previous two.

Example 1
Input
7
Output
0 1 1 2 3 5 8

Example 2
Input
1
Output
0
"""
#n = int(input())
n = 7
# Write your solution here
empty = list()
a = 0
b = 1

for i in range(n):
    empty.append(a)
    c = a + b
    a = b
    b = c
print(" ".join(map(str, empty)))