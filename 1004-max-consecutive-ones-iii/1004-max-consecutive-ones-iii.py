class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        maxi=0
        zeros=0
        left=0 #left
        right=0 #right
        n=len(nums)
        while right<n:
            if nums[right]==0:
                zeros+=1
            if zeros>k:
                if nums[left]==0:
                    zeros-=1
                left+=1
            if zeros <=k:
                maxi=max(maxi,right-left+1)
            right +=1
        return maxi


    


        