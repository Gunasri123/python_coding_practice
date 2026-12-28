"""
Write a program to count the number of words in a given string.

Example 1
Input
Hello World Python
Output
3

Example 2
Input
  I love   coding 
Output
3
"""
import sys
import re
data = sys.stdin.read().split('\n')
str_in = data[0] if data else ''
# Write your solution here

result = str_in.split()
print(len(result))
