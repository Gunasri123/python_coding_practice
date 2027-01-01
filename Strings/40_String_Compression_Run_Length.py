"""
Write a program to compress a given string using run-length encoding:
replace each group of repeated characters with the character and its count.

Example 1
Input
aaabb
Output
a3b2

Example 2
Input
abcc
Output
a1b1c2
"""
#line = input()

# Write your solution here

"""

count

compare a with b not same so a count should be 1 add t0 string acountbcountccount
compare b with c not same so b count should be 1
comparw c with c same so c count should be 2

compare a wirh a same so count should be 2 
compare  a with a same count 3

"""
"""
aabaa

a a b a a
0 1 2 3 4

length 5
newStr = ""
count = 1

loop from 0 to 4

if line[i] == line[i+1] (a == a) same count = 2 newStr = a2
if line[i] == line[i+1] (a == b) not same count = 1: 
if line[i] == line[i+1] (b == a) not same count = 1 newStr = a2b1
if line[i] == line[i+1] (a == a) same count = 2 newStr = a2b1a2








"""
line = "aabaa"
newstr = ""
empty = {}
count = 1
for i in range(0, len(line)-1):
    if line[i] == line[i+1]:
        count = count + 1                         
    else:
        newstr = newstr + line[i] + str(count)     
        count = 1                                  
newstr = newstr + line[-1] + str(count)           # 
print(newstr)
    