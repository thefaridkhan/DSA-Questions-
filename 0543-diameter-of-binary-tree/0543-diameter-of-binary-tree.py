# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.diameter=0

        def solve(node):
            if node==None:
                return 0
            rh=solve(node.right)
            lh=solve(node.left)
            self.diameter=max(self.diameter,rh+lh)
            return 1+ max(lh,rh)
        solve(root)
        return self.diameter
        