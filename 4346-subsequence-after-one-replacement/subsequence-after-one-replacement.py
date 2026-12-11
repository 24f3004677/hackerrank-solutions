class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n == 0:
            return True
        if n > m:
            return False
        pre = [0] * (m + 1)
        for i in range(m):
            pre[i + 1] = pre[i]
            if pre[i + 1] < n and s[pre[i + 1]] == t[i]:
                pre[i + 1] += 1
        suf = [0] * (m + 1)
        for i in range(m - 1, -1, -1):
            suf[i] = suf[i + 1]
            if suf[i] < n and s[n - 1 - suf[i]] == t[i]:
                suf[i] += 1
        if pre[m] == n:
            return True
        for p in range(m):
            if pre[p] + suf[p + 1] >= n - 1:
                return True

        return False