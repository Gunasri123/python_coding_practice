# FizzBuzz

"""
Print numbers from 1 to n. 
For multiples of 3, print 'Fizz'. 
For multiples of 5, print 'Buzz'. 
For multiples of both 3 and 5, print 'FizzBuzz'.

Input
5
Output
1
2
Fizz
4
Buzz
Numbers 1-5 with 3→Fizz, 5→Buzz
"""

n = int(input())
for i in range(1, n + 1):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)