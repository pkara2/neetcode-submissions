
class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head:
            return None
        
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        prev = None
        cur = slow

        while cur:
            cur.next, prev, cur = prev, cur, cur.next

        first = head
        second = prev

        while second.next:
            first.next, first = second, first.next
            second.next, second = first, second.next
            

        