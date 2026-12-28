"""
Leap Year Checker
Write a program to check if a given year is a leap year. A leap year is divisible by 4, except for century years which must be divisible by 400.

Example 1
Input
2023
Output
NO
2023 is not divisible by 4
Example 2
Input
2024
Output
YES

"""
year = int(input())

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("YES")
else:
    print("NO")