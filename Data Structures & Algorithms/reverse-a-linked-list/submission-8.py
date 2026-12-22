# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr = head
        prev = None


        while curr:
            # temp store next pointer
            temp = curr.next

            # reverse pointer
            curr.next = prev

            # move pointers up
            prev = curr
            curr = temp

        return prev
        