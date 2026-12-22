# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        # Approach: bfs each level, retain last value in res
        res = []

        # add root node to q
        q = collections.deque()
        q.append(root)

        while q: 
            rightSide = None

            # iterate through q (one loop per level)
            for i in range(len(q)):
                visited = q.popleft()

                if visited:
                    rightSide = visited

                    # append children to deque
                    q.append(visited.left)
                    q.append(visited.right)

            # save one non-null val to res per level (last val)
            if rightSide:
                res.append(rightSide.val)
        
        return res
                