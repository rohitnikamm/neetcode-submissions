# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = node = ListNode() #Placeholder for head and new list


        while list1 and list2: #while both are non empty/null
            if list1.val < list2.val: #if value of list1<list2
                node.next = list1 #list1 node
                list1 = list1.next #update list1 pointer
            else:#if list2 <= list1
                node.next = list2
                list2 = list2.next
            node = node.next #update node
        
        if list1: #if just one of the list are null rather than both like said in the while statement
            node.next = list1
        elif list2:
            node.next = list2
            
        return dummy.next

