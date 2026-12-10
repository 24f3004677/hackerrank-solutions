class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        match_ = {v: i for i, v in enumerate(nums)}
        for old, new in operations:
            idx = match_.pop(old)      
            nums[idx] = new         
            match_[new] = idx          

        return nums

        
        