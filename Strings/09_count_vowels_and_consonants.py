"""
Write a program to count the number of vowels and consonants in a given string.

Example 1
Input
Programming
Output
Vowels: 3
Consonants: 8
Vowels: o,a,i and Consonants: P,r,g,r,m,m,n,g

"""
line = input()

Vowels = 0
Consonants = 0

for ch in line:
    if ch in ('a','e','i','o','u'):
        Vowels = Vowels + 1
    elif ch.isalpha():
        Consonants = Consonants + 1
print("Vowels:", Vowels)
print("Consonants:", Consonants)