"""

Print a pyramid pattern using stars. For input n, print n rows where row i has (n-i) leading spaces and (2*i-1) stars.

Example 1
Input
3
Output
  *
 ***
*****
Centered pyramid pattern"""
n = int(input())
for i in range(1, n+1):
    for k in range(1,(n-i)+1):
        print(" ",end="")
    for j in range(1,((2*i)-1)+1):
        
        print("*",end="")
    
    print("")