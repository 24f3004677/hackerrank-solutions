class Solution:
    def simulateArray(self, nums: list[int], k: int) -> list[int]:
        n=len(nums)
        for _ in range(k):
            updated=nums[:]
            left=False
            right=False
            for i in range(len(nums)):
                left  = (i > 0     and nums[i] >  nums[i - 1])
                right = (i < n - 1 and nums[i] <= nums[i + 1])
                if left and not right:
                    updated[i]+=1
                elif not left and right:
                    updated[i]-=1
                left,right=False,False
            nums[:]=updated
        return nums
                