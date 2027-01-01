"""
Write a program to capitalize the first letter of each word in a given sentence.

Example 1
Input
hello world python
Output
Hello World Python

Example 2
Input
i love coding
Output
I Love Coding
"""
#line = input()
sentence = "hello world python"
sentences = sentence.split()

for i in sentences:
    sentences[sentences.index(i)] = i.capitalize()
print(" ".join(sentences))
