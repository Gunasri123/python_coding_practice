"""
Write a program to check if a given string is a palindrome (reads the same forwards and backwards).

Example 1
Input
madam
Output
YES
madam reads the same forwards and backwards

Example 2
Input
racecar
Output
YES
"""
import sys

line = sys.stdin.readline().rstrip('\n').rstrip('\r').lower()
# Write your solution here

newStr = ""

# madam
for i in range(len(line), 0, -1):
    #print(line[i-1])
    newStr = newStr + line[i-1]
#print(newStr)

if line == newStr:
    print("YES")
else:
    print("NO")