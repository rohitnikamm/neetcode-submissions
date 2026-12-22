# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # Initialize two pointers, both starting at the head of the list
        slow, fast = head, head

        # Continue looping as long as fast can move two steps ahead
        while fast and fast.next: #we use fast and fast.next to ensure fast has space to move forward so there are no issues if it has no space to move to
            # Move the slow pointer one step ahead
            slow = slow.next
            # Move the fast pointer two steps ahead
            fast = fast.next.next
            
            # If slow and fast pointers meet, there's a cycle so return True
            if slow == fast:
                return True

        # If we exit the loop, fast reached the end, so no cycle exists
        return False
