"""
Write a program to print the first letter of each word in a given string.

Example 1
Input
Hello World Python
Output
HWP

Example 2
Input
i love coding
Output
ilc
"""
import sys
import re
data = sys.stdin.read().split('\n')
str_in = data[0] if data else ''
# Write your solution here

newList = str_in.split(" ")
newStr = ""

for element in newList:
    newStr = newStr + element[0]
print(newStr)
