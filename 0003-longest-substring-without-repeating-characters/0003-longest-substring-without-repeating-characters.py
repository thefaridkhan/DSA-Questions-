class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        mydict={}
        left=0
        right=0
        maxi=0
        n=len(s)
        while right <n:
            if s[right] in mydict:
                left=max(left,mydict[s[right]]+1)
            maxi=max(maxi,right-left+1)
            mydict[s[right]]=right
            right+=1
        return maxi


        