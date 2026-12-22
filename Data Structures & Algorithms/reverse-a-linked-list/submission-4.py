# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # Iterative linked list
        # 1) Two pointers at n and n+1
        prev = None
        curr = head

        # 2) Iterate through end of list (till curr is non null)
        while curr:
            #temp var
            nxt = curr.next
            
            # 3) Swap prev and curr node (curr.next is temp n+1 val)
            curr.next = prev
            prev = curr
            curr = nxt
        # Return head (previous pointer is located there now)
        return prev