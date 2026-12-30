"""
Write a program to find the first non-repeated character in a given string.
If every character repeats, print None.

Example 1
Input
swiss
Output
w

Example 2
Input
aabb
Output
None
"""
str_val = input().strip()

# Print the first non-repeated character in s, or 'None'

newstr = ""
for ch in str_val:
    #newstr = newstr+ch
    if str_val.count(ch) == 1:
        newstr = newstr+ch

if newstr:
    print(newstr[0])
else:
    print("None")

