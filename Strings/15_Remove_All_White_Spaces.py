"""
Write a program to remove all white spaces from a given string.

Example 1
Input
Hello World Python
Output
HelloWorldPython

Example 2
Input
  a b  c 
Output
abc
"""
import sys
import re
data = sys.stdin.read().split('\n')
str_in = data[0] if data else ''
# Write your solution here

print(str_in.replace(" ","").strip())

