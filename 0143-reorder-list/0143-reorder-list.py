# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        slow, fast = head, head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        prev, curr = None, slow.next
        slow.next = None
        while curr:
            t = curr.next
            curr.next = prev
            prev, curr = curr, t

        curr, mid = head, prev
        while mid:
            t = curr.next
            curr.next = mid
            mid = mid.next
            curr.next.next = t
            curr = t
        
