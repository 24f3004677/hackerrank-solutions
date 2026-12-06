class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        # solution 1
        # officer=0
        # minister=list()
        # while officer!=len(nums):
        #     if nums[officer] not in minister:
        #         minister.append(nums[officer])
        #     officer+=1
        # nums[:]=minister
        # solution 2
        # nums[:]=sorted(set(nums))
        # return len(nums)
        # Edge case: if the array is empty
        # solution 3
        if not nums:
            return 0
        
        # k is our "slow pointer" / "officer" tracking where to put the next unique number
        k = 1 
        
        # i is our "fast pointer" / "scanner" looking for new unique numbers
        for i in range(1, len(nums)):
            # Because the array is sorted, we only need to check 
            # if the current number is different from the PREVIOUS number
            if nums[i] != nums[i - 1]:
                # If it's unique, overwrite the duplicate at index k
                nums[k] = nums[i]
                k += 1
                
        # k is now exactly the number of unique elements
        return k
       
