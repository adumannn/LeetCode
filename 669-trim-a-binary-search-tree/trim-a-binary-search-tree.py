# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def trimBST(self, root: TreeNode | None, low: int, high: int) -> TreeNode | None:
        def dfs(node):
            if not node:
                return node

            if node.val < min(low, high):
                return dfs(node.right)
            if node.val > max(low, high):
                return dfs(node.left)
            node.left = dfs(node.left)
            node.right = dfs(node.right)
            return node

        return dfs(root)
