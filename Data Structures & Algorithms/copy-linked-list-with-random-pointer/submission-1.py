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
        # Hashmap of old node to deep copied node
        oldToCopy = { None : None } # Map null to null so if old node is null, then the new node is also null
        
        curr = head
        # 1st pass. Create deep copy and make hashmap
        while curr:
            # Create copy of the node
            copy = Node(curr.val)

            # Map old node to copy
            oldToCopy[curr] = copy

            # Update curr pointer
            curr = curr.next
        
        # Second pass
        curr = head
        while curr:
            # Grab copied node
            copy = oldToCopy[curr]

            # Copy pointers from old node to new nodes
            copy.next = oldToCopy[curr.next]
            copy.random = oldToCopy[curr.random]

            # Update curr
            curr = curr.next
            
        return oldToCopy[head]
