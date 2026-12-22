# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev, curr = None, head

        while curr:
            nxtPos = curr.next #place to store nxtPos
            curr.next = prev #move value of next pointer behind prev

            prev = curr #move pointers forward
            curr = nxtPos
        return prev