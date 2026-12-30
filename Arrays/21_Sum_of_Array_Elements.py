"""
Write a program to find the sum of all elements in a given array.

Example 1
Input
1 2 3 4 5
Output
15

Example 2
Input
10 -2 7
Output
15
"""
import sys
#data = sys.stdin.read().split()
#n = int(data[0])
#arr = [int(x) for x in data[1:1+n]]
arr = [1, 2, 3, 4, 5]
# Write your solution here
sumArr = 0

for a in arr:
    sumArr = sumArr +a
print(sumArr)
