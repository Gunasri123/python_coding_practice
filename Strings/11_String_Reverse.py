"""
Write a Java program to reverse a given string.

Example 1
Input
Java
Output
avaJ
Each character is taken from end to beginning

Example 2
Input
hello
Output
olleh
"""
import sys
line = sys.stdin.readline().rstrip('\n').rstrip('\r')
# Write your solution here

newStr = ""

# madam
for i in range(len(line), 0, -1):
    #print(line[i-1])
    newStr = newStr + line[i-1]
print(newStr)

#print("hello"[::-1])


