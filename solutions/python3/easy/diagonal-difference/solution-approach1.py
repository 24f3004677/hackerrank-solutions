# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/diagonal-difference/problem?isFullScreen=true
# Problem     Diagonal Difference
# Difficulty  Easy
# Subdomain   Warmup
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-01, 10:03 p.m.
# ──────────────────────────────────────────────────

#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'diagonalDifference' function below.
#
# The function is expected to return an INTEGER.
# The function accepts 2D_INTEGER_ARRAY arr as parameter.
#

def diagonalDifference(arr):
    # Write your code here
    # left diagonal
    ld=0
    for i in range(len(arr[0])):
        ld+=arr[i][i]
    # right diagonal
    j=len(arr[0])
    rd=0
    for i in range(len(arr[0])):
        rd+=arr[i][j-i-1]
    return abs(ld-rd)
        
if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    arr = []

    for _ in range(n):
        arr.append(list(map(int, input().rstrip().split())))

    result = diagonalDifference(arr)

    fptr.write(str(result) + '\n')

    fptr.close()
