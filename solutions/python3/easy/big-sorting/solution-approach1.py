# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/big-sorting/problem?isFullScreen=true
# Problem     Big Sorting
# Difficulty  Easy
# Subdomain   Sorting
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-02, 01:17 p.m.
# ──────────────────────────────────────────────────

#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'bigSorting' function below.
#
# The function is expected to return a STRING_ARRAY.
# The function accepts STRING_ARRAY unsorted as parameter.
#

def bigSorting(unsorted):
    # Write your code here
    # b=list(map(int,unsorted))
    # s=sorted(b)
    # s=list(map(str,s))
    # return s
    return sorted(unsorted,key=lambda x:(len(x),x))

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    unsorted = []

    for _ in range(n):
        unsorted_item = input()
        unsorted.append(unsorted_item)

    result = bigSorting(unsorted)

    fptr.write('\n'.join(result))
    fptr.write('\n')

    fptr.close()
