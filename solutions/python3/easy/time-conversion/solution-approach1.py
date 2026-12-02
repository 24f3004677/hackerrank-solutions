# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/time-conversion/problem?isFullScreen=true
# Problem     Time Conversion
# Difficulty  Easy
# Subdomain   Warmup
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-02, 12:56 p.m.
# ──────────────────────────────────────────────────

#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'timeConversion' function below.
#
# The function is expected to return a STRING.
# The function accepts STRING s as parameter.
#

def timeConversion(s):
    # Write your code here
    st = s[-2:]
    s = s[:-2]

    h, m, sec = s.split(':')

    if st == 'PM':
        if int(h) != 12:
            h = str(int(h) + 12)

    elif st == 'AM':
        if int(h) == 12:
            h = '00'

    return f'{h}:{m}:{sec}'
            
        

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    s = input()

    result = timeConversion(s)

    fptr.write(result + '\n')

    fptr.close()
