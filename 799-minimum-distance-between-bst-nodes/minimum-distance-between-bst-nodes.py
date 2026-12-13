# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minDiffInBST(self, root: TreeNode | None) -> int:
        prev = None
        minn = float('inf')

        def dfs(node):
            nonlocal prev, minn

            if not node:
                return
            
            dfs(node.left)
            if not prev is None:
                distance = node.val - prev
                minn = min(minn, distance)
            
            prev = node.val
            dfs(node.right)
        
        dfs(root)
        return minn