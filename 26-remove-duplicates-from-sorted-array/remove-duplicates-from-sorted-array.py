class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        # officer=0
        # minister=list()
        # while officer!=len(nums):
        #     if nums[officer] not in minister:
        #         minister.append(nums[officer])
        #     officer+=1
        # nums[:]=minister
        nums[:]=sorted(set(nums))
        return len(nums)
       
