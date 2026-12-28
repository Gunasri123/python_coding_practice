
"""
Write a program that takes three sides of a triangle and classifies it as Equilateral, Isosceles, or Scalene.

Example 1
Input
10 10 15
Output
Isosceles
Two sides are equal (10 and 10)
Example 2
Input
5 5 5
Output
Equilateral
"""
a, b, c = map(int, input().split())

if a == b and b == c:
    print("Equilateral")
elif a == b or b == c or c == a:
    print("Isosceles")
else:
    print("Scalene")