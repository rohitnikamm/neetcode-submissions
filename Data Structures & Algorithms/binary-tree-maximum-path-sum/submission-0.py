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
            # base case check
            if not root:
                return 0
            
            # Recursively get max path
            leftMax = dfs(root.left)
            rightMax = dfs(root.right)
            # Get rid of negatives in case leftMax or rightMax has neg values
            leftMax = max(leftMax, 0)
            rightMax = max(rightMax, 0)

            # Check if subtree WITH split > curr max value calculation otherwise keep it the same
            res[0] = max(res[0], root.val + leftMax + rightMax)

            # Return max value WITHOUT split
            return root.val + max(leftMax, rightMax)

        dfs(root)
        return res[0]