# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        # Idea: we have a pointer starting at head and node going to the end of the linked list. the node will then come backwards and compare value to pointer which moves forwards.
        self.pointer = head

        def rec(currNode):
            # if we are not at the end of the list, 
            if currNode is not None:
                # check next node before we continue incrementation
                if not rec(currNode.next):
                    return False
                # compare current node and pointer
                if self.pointer.val != currNode.val:
                    return False
                # move pointer up
                self.pointer = self.pointer.next

            return True

        return rec(head)