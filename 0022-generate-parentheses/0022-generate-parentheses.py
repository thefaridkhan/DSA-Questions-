class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        result=[]
        brackets=[""]*(2*n)
        def solve(index,total):
            if index >= len(brackets):
                if total==0:
                    result.append("".join(brackets))
                return
            if total>n or total<0:
                return 

            brackets[index]="("
            solve(index+1,total+1)
            brackets[index]=")"
            solve(index+1,total-1)
        solve(0,0)
        return result




        