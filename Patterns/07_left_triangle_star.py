"""
Print a left-aligned triangle pattern. For input n, print n rows in reverse order.

Example 1
Input
3
Output
***
**
*
Reverse triangle pattern
"""

n = int(input())
for i in range(n, 0, -1): 
    for j in range(1,i+1):
        print("*",end="")
    print("")
