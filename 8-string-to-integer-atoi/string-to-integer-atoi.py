class Solution:
    def myAtoi(self, s: str) -> int:
        INT_MAX = 2**31 - 1      # 2147483647
        INT_MIN = -2**31         # -2147483648

        i, n = 0, len(s)

        # 1. skip leading spaces
        while i < n and s[i] == ' ':
            i += 1

        # 2. sign, only at the front
        sign = 1
        if i < n and s[i] in '+-':
            if s[i] == '-':
                sign = -1
            i += 1

        # 3. digits, accumulated manually; clamp before overflow
        num = 0
        while i < n and '0' <= s[i] <= '9':
            d = ord(s[i]) - ord('0')          # '0'..'9' -> 0..9, no int()
            if num > (INT_MAX - d) // 10:     # num*10 + d would exceed INT_MAX
                return INT_MAX if sign == 1 else INT_MIN
            num = num * 10 + d
            i += 1

        return sign * num