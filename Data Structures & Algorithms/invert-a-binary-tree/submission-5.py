# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        # base case (empty node)
        if not root:
            return None

        # swap children nodes
        tmp = root.left
        root.left = root.right
        root.right = tmp

        # recursively visit left and right trees
        self.invertTree(root.left)
        self.invertTree(root.right)

        return root