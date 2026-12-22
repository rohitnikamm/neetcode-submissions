# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        res = 0  # This will store the maximum diameter found to be returned later.

        def dfs(root): #funct returns height
            nonlocal res  # Allow the inner function to modify the outer 'res' variable.

            if not root:
                return 0  # Base case: If the node is None, return 0 as there's no depth.

            # Recursively find the depth of the left and right subtrees.
            left = dfs(root.left)
            right = dfs(root.right)

            # Update the maximum diameter with the current node's diameter (left + right).
            res = max(res, left + right)

            # Return the height of the current node's subtree (1 + max of left and right).
            #This info will be used by its parent node to calc final diameter
            return 1 + max(left, right)

        dfs(root)  # Start the DFS traversal from the root.
        return res  # The result is the final maximum diameter found.