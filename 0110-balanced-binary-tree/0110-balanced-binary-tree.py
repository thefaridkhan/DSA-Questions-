# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        def solve(node):
            if node == None:
                return 0
            Rh=solve(node.right) #right height 
            if Rh==-1:
                return -1

            Lh=solve(node.left) #left height
            if Lh ==-1:
                return -1

            if abs(Rh-Lh)>1:
                return -1

            return 1+ max(Lh,Rh)
        
        x=solve(root)
        if x==-1:
            return False
        else:
            return True 
