
class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head:
            return None

        # 1. Find the middle
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # --- THE CRUCIAL SPLIT ---
        # This shows the interviewer you know how to prevent cycles!
        curr = slow.next
        slow.next = None 
        
        # 2. Reverse the second half
        prev = None
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        # 3. Merge the two lists
        first, second = head, prev
        while second:  # Clean loop condition because of the split
            tmp1, tmp2 = first.next, second.next
            
            first.next = second
            second.next = tmp1
            
            first, second = tmp1, tmp2
        