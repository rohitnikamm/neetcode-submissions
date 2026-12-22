# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # Tortoise & Hare Algorithm
        # 1) Start pointers at same position
        slow, fast = head, head

        # While fast pointer is not null
        while fast and fast.next:
            # 2) Move pointers up
            slow = slow.next
            fast = fast.next.next

            # 3) f we visit a location twice then its a cycle
            if slow == fast:
                return True

        # If we reach null, then no cycle exists 
        return False