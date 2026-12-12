# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deepestLeavesSum(self, root: TreeNode | None) -> int:
        
        max_depth = -1
        total = 0

        def helper(node, depth):
            nonlocal max_depth, total

            if node is None:
                return
            
            if depth > max_depth:
                max_depth = depth
                total = node.val
            elif depth == max_depth:
                total += node.val

            helper(node.left, depth + 1)
            helper(node.right, depth + 1)

        helper(root, 0)
        return total