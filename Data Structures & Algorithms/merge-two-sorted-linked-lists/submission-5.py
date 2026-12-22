# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # Why do we need a dummy node? - so we can add into an exisitng array 

        # make empty list using first node being dummy node
        dummy = ListNode()
        tail = dummy

        # iterate until both are non-empty
        while list1 and list2:

            # compare and add sub-list val to output if smaller
            if list1.val < list2.val:
                tail.next = list1

                # move sub-list pointer up
                list1 = list1.next

            else:
                tail.next = list2
                list2 = list2.next

            # move dummy list pointer up
            tail = tail.next

        # add remaining values of non-null sub-list to dummy list
        tail.next = list1 or list2

        return dummy.next # return as head


