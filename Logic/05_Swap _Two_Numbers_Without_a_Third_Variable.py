"""
Read two integers and swap them WITHOUT using a third variable. Print the swapped values separated by a space.

Example 1
Input
3 8
Output
8 3
a+b / a-b arithmetic swaps the values in place

Example 2
Input
10 25
Output
25 10
"""
a, b = map(int, input().split())

# Swap a and b WITHOUT a third variable, then print them

b = a+b 
a = b - a 
b = b -a 

print(a,b)

n =4
for i in range(1, n+1):
    for j in range(1,i+1):
        print("*",end=" ")
        

