# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

import heapq

class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        nodes = []
        head = ListNode()
        for idx, node in enumerate(lists):
            if node:
                heapq.heappush(nodes, (node.val, idx, node))
        
        curr = head
        while nodes:
            _, idx, node = heapq.heappop(nodes)
            curr.next = node
            curr = curr.next
            t = node.next
            if t:
                heapq.heappush(nodes, (t.val, idx, t))
            
        return head.next
        