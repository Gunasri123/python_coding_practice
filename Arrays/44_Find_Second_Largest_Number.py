"""
Write a program to find the second largest number in a given array.
The first line is the array size. Repeated numbers count once.

Example 1
Input
5
10 5 8 20 15
Output
15

Example 2
Input
4
7 7 3 1
Output
3
"""
#n = int(input())
#arr = list(map(int, input().split()))
arr = [10, 5, 8, 20, 15]
# Write your solution here
arr.sort()
sorted_arr = sorted(set(arr), reverse=True)
if len(sorted_arr) >= 2:
    print(sorted_arr[1])    
else:
    print("No second largest number exists.")
