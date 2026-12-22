# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        # DFS
        
        # Max path
        res = [root.val]

        def dfs(root):
            # 1) base case check
            if not root:
                return 0
            
            # 2) Recursively get max path at lowest nodes
            leftMax = dfs(root.left)
            rightMax = dfs(root.right)
            # Get rid of negatives in case leftMax or rightMax has neg values
            leftMax = max(leftMax, 0)
            rightMax = max(rightMax, 0)

            # 3) Check if subtree WITH split > curr max value calculation since then it would become our solution, otherwise keep it the same
            res[0] = max(res[0], root.val + leftMax + rightMax)

            # 4) Return max value WITHOUT split
            return root.val + max(leftMax, rightMax)

        dfs(root)
        return res[0]