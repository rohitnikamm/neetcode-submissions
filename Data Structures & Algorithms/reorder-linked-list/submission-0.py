# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # Step 1: Find the middle of the list
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # Step 2: Reverse the second half of the list
        second = slow.next  # Start of the second half
        prev = slow.next = None  # Disconnect the first half from the second
        while second:
            tmp = second.next  # Temporarily store the next node
            second.next = prev  # Reverse the current node's pointer
            prev = second  # Move 'prev' one step forward
            second = tmp  # Move to the next node in the original second half

        # Step 3: Merge the two halves
        first, second = head, prev  # 'first' starts from the head, 'second' from the reversed list
        while second:
            tmp1, tmp2 = first.next, second.next  # Temporarily store the next nodes
            first.next = second  # Link the current node of 'first' to the 'second' list node
            second.next = tmp1  # Link the current node of 'second' to the next node in 'first'
            first, second = tmp1, tmp2  # Move both pointers forward