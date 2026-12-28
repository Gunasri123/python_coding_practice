"""
Write a program to check if two given strings are anagrams
(contain the same characters with the same frequency, ignoring case).

Example 1
Input
listen
silent
Output
YES

Example 2
Input
hello
world
Output
NO
"""
import sys
lines = sys.stdin.read().split('\n')
s1 = lines[0] if len(lines) > 0 else ''
s2 = lines[1] if len(lines) > 1 else ''

# Write your solution here
sorted(s1)                
sorted(s2)               
if sorted(s1) == sorted(s2):
    print("YES")
else:
    print("NO")
