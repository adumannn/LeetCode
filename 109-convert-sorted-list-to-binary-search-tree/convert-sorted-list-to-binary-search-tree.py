# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sortedListToBST(self, head: ListNode | None) -> TreeNode | None:
        if not head:
            return None
        if not head.next:
            return TreeNode(head.val)

        slow_prev = None
        slow = head
        fast = head
        def mid(head):
            nonlocal slow, fast, slow_prev

            while fast and fast.next:
                slow_prev = slow
                slow = slow.next
                fast = fast.next.next
            
            return slow.val

        root = TreeNode(mid(head))
        slow_prev.next = None

        root.left = self.sortedListToBST(head)
        root.right = self.sortedListToBST(slow.next)

        return root