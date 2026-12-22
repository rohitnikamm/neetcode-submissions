# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)  # Step 1: Create a dummy node pointing to the head
        left = dummy  # Step 2: Initialize the left pointer to the dummy node
        right = head  # Step 3: Initialize the right pointer to the head

        # Step 4: Move the right pointer n steps ahead
        while n > 0:
            right = right.next
            n -= 1

        # Step 5: Move both left and right pointers until the right pointer reaches the end/tail of list
        while right:#while right is non-nul/not empty
            left = left.next
            right = right.next

        # Step 6: Skip the target node and delete node in center (left.next)
        #By setting left.next to left.next.next, we essentially skip over the node that needs to be removed, effectively removing it from the linked list.
        left.next = left.next.next

        # Step 7: Return the updated list starting from the original head
        return dummy.next