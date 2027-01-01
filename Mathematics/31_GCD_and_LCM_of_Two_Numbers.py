"""
Write a program to find the GCD and LCM of two given numbers.
GCD is the largest number that divides both.
LCM is the smallest number that both divide.

Example 1
Input
12 18
Output
GCD: 6
LCM: 36

Example 2
Input
5 7
Output
GCD: 1
LCM: 35
"""
#a, b = map(int, input().split())
a, b = 12, 18
# Write your solution here
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a    

def lcm(a, b):
    return (a * b) // gcd(a, b)     

