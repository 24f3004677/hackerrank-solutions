# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/reduced-string/problem?isFullScreen=true
# Problem     Super Reduced String
# Difficulty  Easy
# Subdomain   Strings
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 01:28 p.m.
# ──────────────────────────────────────────────────

#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'superReducedString' function below.
#
# The function is expected to return a STRING.
# The function accepts STRING s as parameter.
#

def superReducedString(s):
    # Write your code here
    uni=sorted(set(s)) # all the unique letters
    p=''
    d=dict()
    # for i in s:
    #     if i not in d:
    #         d[i]=1
    #     else:
    #         d[i]+=1
    # for key,value in d.items():
    #     if value%2==1:
    #         p=p+key
    # if len(p)!=0:
    #     return p 
    # else:
    #     return 'Empty String'  
    stack=[]
    for i in s:
        if stack and stack[-1]==i:
            stack.pop()
        else:
            stack.append(i)
    return "".join(stack) if stack else "Empty String"        
    
    

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    s = input()

    result = superReducedString(s)

    fptr.write(result + '\n')

    fptr.close()
