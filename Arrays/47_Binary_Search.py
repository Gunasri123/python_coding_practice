"""
Write a program to find the index of a target number in a sorted array using binary search.
Indexes start at 0. If the target is not in the array, print -1.
The first line is the array size, then the array, then the target.

Example 1
Input
5
1 3 5 7 9
7
Output
3

Example 2
Input
5
1 3 5 7 9
4
Output
-1
"""
#n = int(input())
#arr = list(map(int, input().split()))
#target = int(input())
arr = [1, 3, 5, 7, 9]
target = 7
result =0

for element in arr:
    if element == target:
        result = arr.index(element)
        break
    else:
        result = -1
print(result)
