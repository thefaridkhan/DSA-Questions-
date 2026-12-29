class Solution:
    def maxScore(self, nums: list[int], k: int) -> int:
        n=len(nums)
        maxi=0
        ls=0
        rs=0
        if n==k:
            return sum(nums)
        for i in range(0,k):
            ls+=nums[i]
        maxi=ls
        ri=n-1
        for i in range(k-1,-1,-1):
            ls-=nums[i]
            rs+=nums[ri]
            maxi=max(maxi,ls+rs)
            ri-=1
        return maxi


        