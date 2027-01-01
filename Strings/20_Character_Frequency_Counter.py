"""
Write a program to count how many times each character appears in a given string.
Print the characters in the order they first appear.

Example 1
Input
hello
Output
h: 1
e: 1
l: 2
o: 1

Example 2
Input
aab
Output
a: 2
b: 1
"""
import sys

s = input().strip()

# Print each character and its count in first-appearance order, e.g. h=1
empty = {}
for ch in s:
    empty[ch] =  s.count(ch)
for ch in empty:
    print(f"{ch}={empty[ch]}")
   

