"""
Write a program to rotate a given array to the left by k positions
(the first k numbers move to the end, in the same order).
The first line is the array size, then the array, then k.

Example 1
Input
5
1 2 3 4 5
2
Output
3 4 5 1 2

Example 2
Input
3
1 2 3
4
Output
2 3 1
"""
#n = int(input())
#arr = list(map(int, input().split()))
#k = int(input())
arr = [1, 2, 3, 4, 5]
k = 2
# Write your solution here
k = k % len(arr)
rotateList = arr[:k]
print(*(arr[k:]+rotateList))

