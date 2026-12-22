# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # 1) Insert dummy node at head of list
        dummy = ListNode(0, head)

        # 2) Initialize pointers
        l = dummy
        r = head

        # 3) move right pointer to get to nth value
        while n > 0 and r:
            r = r.next
            n -= 1

        # 4) Shift both pointers to get l to its position
        while r:
            l = l.next
            r = r.next

        # 5) Delete node
        l.next = l.next.next #update pointer

        # 6) Return updated list
        return dummy.next