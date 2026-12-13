# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode | None:
        
        def build(ino, post):
            if not ino or not post:
                return

            root = TreeNode(post.pop())
            i = ino.index(root.val)

            root.right = build(ino[i+1:], post)
            root.left = build(ino[:i], post) 

            return root

        return build(inorder, postorder)