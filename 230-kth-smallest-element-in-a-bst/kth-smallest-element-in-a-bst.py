# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        self.cnt = 0
        self.res = None

        def dfs(node):
            if not node or self.res:
                return
            
            dfs(node.left)
            self.cnt+=1
            if self.cnt == k:
                self.res = node
                return
            dfs(node.right)
        
        dfs(root)
        return self.res.val