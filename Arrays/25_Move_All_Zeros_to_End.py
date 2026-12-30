"""
Write a program to move all zeros in a given array to the end,
keeping the order of the other elements.

Example 1
Input
0 1 0 3 12
Output
1 3 12 0 0

Example 2
Input
4 0 5 0 6
Output
4 5 6 0 0
"""
import sys

#arr = list(map(int, sys.stdin.readline().split()))
arr = [0,1, 0, 3, 12]
print("Original Array:", *arr, "")

for a in arr:
   print(a, end=" ") 
   if a == 0:
      x = arr.pop(arr.index(a))
      print(x)
      arr.append(x)
print("\nArray after moving all zeros to the end:", *arr, "")

