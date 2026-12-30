"""
Write a program to sort a given array in ascending order.

Example 1
Input
5 2 9 1 3
Output
1 2 3 5 9

Example 2
Input
4 -1 4 0
Output
-1 0 4 4
"""
import sys
#data = sys.stdin.read().split()
#n = int(data[0])
#arr = [int(x) for x in data[1:1+n]]
# Write your solution here

arr = [5,3,8,1]

arr.sort()
print(sorted(arr, reverse=False))
print(arr.reverse())
