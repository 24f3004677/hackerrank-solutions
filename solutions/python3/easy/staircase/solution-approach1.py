# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/staircase/problem?isFullScreen=true
# Problem     Staircase
# Difficulty  Easy
# Subdomain   Warmup
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-02, 11:56 a.m.
# ──────────────────────────────────────────────────

#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'staircase' function below.
#
# The function accepts INTEGER n as parameter.
#

def staircase(n):
    # Write your code here
    # for i in range(1,n):
    #     print(' '*(n-i)+'#'*(i))
    # print('#'*n)
    for i in range(n):
        print(' '*(n-i-1)+'#'*(i+1))
        

if __name__ == '__main__':
    n = int(input().strip())

    staircase(n)
