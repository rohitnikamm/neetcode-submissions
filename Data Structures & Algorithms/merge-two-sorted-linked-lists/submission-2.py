# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # 1) Create dummy node
        dummy = ListNode()
        tail = dummy 

        # 2) Iterate through lists and pull smaller value into output
        while list1 and list2:
            if list1.val < list2.val:
                tail.next = list1 # set the next tail value to l1
                list1 = list1.next #move list1 node pointer up

            else: # if values == then insert l2 value
                tail.next = list2
                list2 = list2.next

            # update tail pointer to whatever we set it to ^^
            tail = tail.next

        # 3) Take remaining portion of list append it to output
        if list1:
            tail.next = list1
        elif list2:
            tail.next = list2

        return dummy.next