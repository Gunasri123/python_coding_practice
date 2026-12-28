"""
Write a program to remove the leading zeros from a given string of digits.
If the string contains only zeros, print 0.

Example 1
Input
00012300
Output
12300

Example 2
Input
0000
Output
0
"""
import sys
import re
data = sys.stdin.read().split('\n')
str_in = data[0] if data else ''
# Write your solution here

result = str_in.lstrip("0")
print(result)

