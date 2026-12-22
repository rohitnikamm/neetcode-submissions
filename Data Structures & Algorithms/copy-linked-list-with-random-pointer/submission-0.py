"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        oldToCopy = { None: None } # If value is null map it to null

        # 1st Pass: Deep copy the nodes
        curr = head
        while curr:
            # Hashmap old node to copy node
            copy = Node(curr.val)
            oldToCopy[curr] = copy

            curr = curr.next
        
        # 2nd Pass: Map random pointers
        curr = head
        while curr:
            copy = oldToCopy[curr]
            copy.next = oldToCopy[curr.next]
            copy.random = oldToCopy[curr.random]
            curr = curr.next

        return oldToCopy[head] 
