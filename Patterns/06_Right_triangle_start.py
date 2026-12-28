"""
Print a right triangle pattern using stars. For input n, print n rows where row i has i stars.

Example 1
Input
3
Output
*
**
***
Row 1 has 1 star, row 2 has 2 stars, row 3 has 3 stars
"""

n = int(input())
for i in range(1, n+1):
    for j in range(1,i+1):
        print("*",end="")
    print("")
        