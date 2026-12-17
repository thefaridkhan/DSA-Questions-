class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        nums=sorted(candidates)
        result=[]
        total=target
        
        def backtrack(index,total,subset):
            if total==0:
                result.append(subset.copy())
                return
            if total<0:
                return 
            for i in range(index,len(nums)):
                if i >index and nums[i]==nums[i-1]:
                    continue
                subset.append(nums[i])
                sum=total-nums[i]
                backtrack(i+1,sum,subset)
                subset.pop()
        backtrack(0,total,[])
        return result

        