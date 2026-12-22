# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        # BFS
        res = []

        # Queue
        q = collections.deque()
        q.append(root)

        while q:
            # Count elements in queue
            qLen = len(q)

            # Create sublist
            level = []

            for i in range(qLen):
                # Pop element to sublist
                node = q.popleft()

                # Add its children
                if node:
                    level.append(node.val) # add node to list level
                    q.append(node.left)
                    q.append(node.right)
            
            # Package list into queue
            if level:
                res.append(level)
        return res