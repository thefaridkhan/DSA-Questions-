class Solution:
    def canJump(self, nums: list[int]) -> bool:
        max_index=0
        for i in range(0,len(nums)):
            if max_index<i:
                return False 
            max_index=max(max_index,i+nums[i])
        return True 
        