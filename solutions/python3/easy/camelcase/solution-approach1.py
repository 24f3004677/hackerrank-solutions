# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/camelcase/problem?isFullScreen=true
# Problem     CamelCase
# Difficulty  Easy
# Subdomain   Strings
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 02:07 p.m.
# ──────────────────────────────────────────────────

#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'camelcase' function below.
#
# The function is expected to return an INTEGER.
# The function accepts STRING s as parameter.
#

def camelcase(s):
    # Write your code here
    word=0
    l=len(s)
    j=0
    def check(p):
        
        for i in p:
            if i.isupper():
                return True
        return False
    for i in range(l):
        if s[i].isupper():
            word+=1
            if j==0 and check(s[0:i])==False:
                word+=1
                j=1
    if word!=0:
        return word
    else:
        return 1
            

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    s = input()

    result = camelcase(s)

    fptr.write(str(result) + '\n')

    fptr.close()
