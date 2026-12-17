class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        result=[]
        subset=[]
        def solve(index,total ,subset,nums,target ,result):
            if total==target:
                result.append(subset.copy())
                return
            elif total>target:
                return
            elif index>=len(nums):
                return

            Sum =total+nums[index]
            subset.append(nums[index])
            solve(index,Sum,subset,nums,target,result)
            Sum=total
            subset.pop()
            solve(index+1,Sum,subset,nums,target,result)

        solve(0,0,[],candidates,target,result)
        return result

        