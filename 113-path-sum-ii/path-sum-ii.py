# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> list[list[int]]:
        ans = []
        def dfs(node, curSum, path):
            if node is None:
                return
            curSum += node.val
            path.append(node.val)
            if not node.left and not node.right and curSum == targetSum:
                ans.append(path[:])

            dfs(node.left, curSum, path)
            dfs(node.right, curSum, path)
            path.pop()
        dfs(root, 0, [])
        return ans