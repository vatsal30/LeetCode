# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

import heapq

class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        nodes = [(node.val, idx, node) for idx, node in enumerate(lists) if node]
        heapq.heapify(nodes)
        head = ListNode()        
        curr = head
        while nodes:
            _, idx, node = nodes[0]
            curr.next = node
            curr = node
            if curr.next:
                heapq.heapreplace(nodes, (node.next.val, idx, node.next))
            else:
                heapq.heappop(nodes)
        return head.next
        