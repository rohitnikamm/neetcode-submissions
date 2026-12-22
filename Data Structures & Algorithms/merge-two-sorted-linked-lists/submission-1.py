# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = node = ListNode() #create a LinkedList with name of node and dummy val

        while list1 and list2: #while both lists are non empty/null or full
            if list1.val < list2.val: #if value of list1 < list2
                node.next = list1 #add value from list1 to node list
                list1 = list1.next #update list1 pointer to next val
            else: #if list1 value > list2 value
                node.next = list2 #add value from list2 to node list
                list2 = list2.next #update list2 pointer to next value
            node = node.next #update pointer pos of node LinkedList

        if list1: #if just list1 is non-empty or null while list2 is empty
            node.next = list1 #insert list1 list at end of result
        elif list2: #if only list2 is non-empty or null while list1 is empty
            node.next = list2 #insert list2 at end of node list

        return dummy.next #return dummy list

