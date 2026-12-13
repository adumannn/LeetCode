# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def balanceBST(self, root: TreeNode | None) -> TreeNode | None:
        def dfs(node, vals):
            if not node:
                return
            dfs(node.left, vals)
            vals.append(node.val)
            dfs(node.right, vals)

            return vals
            
        def build(vals, l, r):
            if l > r:
                return None

            mid = (l + r) // 2
            root = TreeNode(vals[mid])

            root.left = build(vals, l, mid - 1)
            root.right = build(vals, mid + 1, r)
            return root

        vals = dfs(root, [])    
        return build(vals, 0, len(vals) - 1)    