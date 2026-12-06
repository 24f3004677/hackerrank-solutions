class Solution:
    def maxSum(self, nums: List[int]) -> int:
        sums=float('-inf')
        current =0
        for i in sorted(list(set(nums)),reverse=True):
            current +=i
            if sums<current:
                sums=current 
        return sums           
            