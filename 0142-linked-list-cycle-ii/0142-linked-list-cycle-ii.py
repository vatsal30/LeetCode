# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        slow, fast = head, head
        isCycle = False
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                isCycle = True
                break
        
        print(isCycle)
        if isCycle:
            curr = head
            while curr and slow:
                if curr == slow:
                    return curr
                curr = curr.next
                slow = slow.next
        return None
        