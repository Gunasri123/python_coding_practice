"""
Write a program to check if a given string is a valid email address using a regular expression.

Example 1
Input
user@example.com
Output
YES

Example 2
Input
user@com
Output
NO
"""
import sys
email = sys.stdin.readline().rstrip('\n')

# Write your solution here

if '@' in email and email.endswith(".com"):
    print("Valid")
else:
    print("Invalid")


import sys
import re

email = sys.stdin.readline().strip()
    
pattern = r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'

if re.fullmatch(pattern, email):
    print("Valid")
else:
    print("Invalid")
