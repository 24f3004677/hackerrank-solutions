class Solution:
    def reverse(self, p: int) -> int:
        def is32(v,l):
            return len(v) > 10 or (len(v) == 10 and v > l)

        x=str(p)
        if x[0]=='-':
            x=x[0]+x[1::][::-1]
            if is32(x[1::],'2147483648'):
                return 0
            else:
                return int(x)
        else:
            if is32(x[::-1],'2147483647'):
                return 0
            else:
                return int(x[::-1])