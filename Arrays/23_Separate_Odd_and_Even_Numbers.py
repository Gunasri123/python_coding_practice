"""
Write a program to separate the odd and even numbers of a given array,
keeping their original order.

Example 1
Input
1 2 3 4 5 6
Output
Odd: 1 3 5
Even: 2 4 6

Example 2
Input
7 10 3 8
Output
Odd: 7 3
Even: 10 8
"""
import sys

#arr = list(map(int, sys.stdin.readline().split()))
arr = [0, 1, 2, 3, 4, 5, 6]
# Write your solution here

even = list()
odd = list()

for a in arr:
    if a % 2 == 0:
        even.append(a)
    else:
        odd.append(a)

print("Even Numbers:", *even, "")
print("Odd Numbers:", *odd, "")