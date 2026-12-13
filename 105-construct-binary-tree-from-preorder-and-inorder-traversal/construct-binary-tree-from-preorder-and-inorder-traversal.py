# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        def build(pre, ino):
            if not ino or not pre:
                return
            
            root = TreeNode(pre[0])
            i = ino.index(root.val)
            root.left = build(pre[1: i+1], ino[:i])
            root.right = build(pre[i + 1:], ino[i+1:])
            return root

        return build(preorder, inorder)