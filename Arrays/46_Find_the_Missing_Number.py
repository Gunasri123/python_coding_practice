"""
An array contains the numbers from 1 to n with exactly one number missing.
Write a program to find the missing number.
The first line is n, so the array has n - 1 numbers.

Example 1
Input
5
1 2 4 5
Output
3

Example 2
Input
4
4 1 3
Output
2
"""
#n = int(input())
#arr = list(map(int, input().split()))
n = 5
nums = [1, 2, 4, 5]

nums.sort()
sortedArray = sorted(nums,reverse=False)

for i in range(1,len(sortedArray)+1):
    if i != sortedArray[i-1]:
        print(i)
        break
