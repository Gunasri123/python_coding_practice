"""
Write a program to remove duplicate characters from a given string,
keeping only the first occurrence of each character.

Write a program to remove duplicate characters from a string.

Example 1
Input
programming
Output
progamin
Duplicates removed: r, m, g

Example 2
Input
Hello World
Output
Helo Wrd
"""
import sys
str_val = sys.stdin.readline().rstrip('\n')

# Write your solution here

newstr = ""
for ch in str_val:
    #newstr = newstr+ch
    if str_val.count(ch) == 1:
        newstr = newstr+ch
    elif ch not in newstr:
        newstr = newstr+ch
  

print(newstr)