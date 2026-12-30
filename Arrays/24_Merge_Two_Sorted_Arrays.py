"""
Write a program to merge two sorted arrays into one sorted array.

Example 1
Input
1 3 5
2 4 6
Output
1 2 3 4 5 6

Example 2
Input
1 2 7
2 9
Output
1 2 2 7 9
"""
import sys


# Write your solution here

arr1 = [1, 3, 5]
arr2 = [2, 4, 6]

mergedArr = arr1 + arr2
mergedArr.sort()        
print(sorted(mergedArr))
