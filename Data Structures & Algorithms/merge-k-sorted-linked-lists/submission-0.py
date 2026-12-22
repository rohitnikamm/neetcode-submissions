# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # Merge Sort Algorithm
        if not lists or len(lists) == 0:
            return None
        
        # Merge pairs of linked lists until one remains
        while len(lists) > 1:
            mergedLists = []
            
            for i in range(0, len(lists), 2): # iterate through all lists by two since we are going by pairs
                l1 = lists[i]
                l2 = lists[i+1] if (i+1) < len(lists) else None # ensure list2 is in bounds

                mergedLists.append(self.mergeList(l1, l2)) # merge sorted lists
            lists = mergedLists # at the end set temp var to merged lists
        return lists[0] # return final list

    # Merge two sorted linked lists
    def mergeList(self, l1, l2):
        dummy = ListNode()
        tail = dummy

        while l1 and l2:
            if l1.val < l2.val:
                tail.next = l1
                l1 = l1.next
            else:
                tail.next = l2
                l2 = l2.next
            tail = tail.next

        if l1:
            tail.next = l1
        if l2:
            tail.next = l2

        return dummy.next