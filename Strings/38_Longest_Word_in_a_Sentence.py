"""
Write a program to find the longest word in a given sentence.
If two words have the same length, print the first one.

Example 1
Input
I love programming
Output
programming

Example 2
Input
red blue pink
Output
blue
"""
#line = input()
line = "I love programming"
# Write your solution here

words = line.split()
length = {}
print(words)
for word in words:
    length[word] = len(word)
print(length)
print(max(length, key=length.get) )
