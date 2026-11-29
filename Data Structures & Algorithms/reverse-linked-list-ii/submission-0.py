# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        if not head or left == right :
            return head

        dummy_node = ListNode(0)
        dummy_node.next = head
        prev = dummy_node

        for _ in range(left -1):
            prev = prev.next
        current = prev.next

        for _ in range(right - left):
            node_to_move = current.next
            current.next = node_to_move.next
            node_to_move.next = prev.next
            prev.next = node_to_move

        head = dummy_node.next

        return head
             
    

        