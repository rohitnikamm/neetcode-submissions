# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        curr = dummy

        carry = 0
        while l1 or l2 or carry:
            # 1) List 1 pointer
            p1 = l1.val if l1 else 0

            # List 2 pointer
            p2 = l2.val if l2 else 0

            # 2) New Digit
            val = p1 + p2 + carry

            # If we have a carry value
            carry = val // 10 # rounds down
            val = val % 10  # pull only from ones place

            # 3) Update new list
            curr.next = ListNode(val)

            # 4) Update pointers
            curr = curr.next
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None

        return dummy.next