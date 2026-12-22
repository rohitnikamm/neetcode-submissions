# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        # Helper function to perform DFS
        def dfs(root):
            # Base case: if the node is None (empty subtree), it's balanced with height 0
            if not root:
                return [True, 0]

            # Recursively check the left and right subtrees
            left = dfs(root.left)
            right = dfs(root.right)

            # Check if the current node is balanced:
            # 1. Both left and right subtrees must be balanced
            # 2. The difference in their heights should be no more than 1
            balanced = left[0] and right[0] and abs(left[1] - right[1]) <= 1

            # Return a list where:
            # - First element is a boolean indicating if the tree is balanced
            # - Second element is the height of the tree
            return [balanced, 1 + max(left[1], right[1])]

        # Start the DFS from the root and return whether the entire tree is balanced
        return dfs(root)[0]