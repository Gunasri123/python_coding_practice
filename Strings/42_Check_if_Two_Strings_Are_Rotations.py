"""
Write a program to check if one string is a rotation of another
(moving letters from the front to the end gives the other string).

Example 1
Input
abcd
cdab
Output
YES

Example 2
Input
abcd
acbd
Output
NO
"""
#s1 = input()
#s2 = input()
s1 = "abcd"
s2 = "cdab"

found = False

if len(s1) == len(s2):              
    for i in range(len(s1)):         
        s1 = s1[1:] + s1[0]         
        if s1 == s2:                
            found = True
            break                    

if found:
    print("YES")
else:
    print("NO")