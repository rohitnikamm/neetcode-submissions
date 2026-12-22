# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        # Approach: bfs each level
        # for each level make a list

        # array to store each level
        res = []

        # add first node (root) to a queue
        q = collections.deque()
        q.append(root)

        # loop while q has vals
        while q:
            level = []

            # iterate through our q
            for i in range(len(q)): 
                # remove first node from our queue and add it to our level
                visited = q.popleft()
                if visited:
                    level.append(visited.val)
                    # add its neighbors to q after to iterate on later
                    q.append(visited.left)
                    q.append(visited.right)
            # ensure we dont add empty list to res
            if level:
                res.append(level)

        return res
