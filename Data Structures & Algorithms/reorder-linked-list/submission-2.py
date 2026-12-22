# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # REVERSE SECOND HALF OF LIST
        # Split list in half and reverse second list
            # Slow and fast pointer till fast gets to end of list, if even number of nodes that means slow.next would be the beginning of the second half of list
            #   If odd then second half of list will be shorter but its fine
        # Reverse link for second list

        # CREATE NEW LIST
        # Two pointers at either ends of the two lists
        # Insert and move pointers inwards

        # Find middle
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # beginning of second half of list
        second = slow.next
        prev = slow.next = None # split into two diff lists

        # reverse second list
        while second:
            #reversing link
            temp = second.next
            second.next = prev

            prev = second
            second = temp
        
        # merge two halves
        first, second = head, prev
        while second:
            temp1, temp2 = first.next, second.next
            first.next = second
            second.next = temp1

            #shift pointers
            first = temp1
            second = temp2


