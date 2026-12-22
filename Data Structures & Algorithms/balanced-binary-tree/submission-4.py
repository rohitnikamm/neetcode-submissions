# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        # recursively get height of left and right subtrees
        # check if difference is no greater than 1
        self.balanced = True

        def getSubtreeHeight(root):
            # base case
            if not root:
                return 0

            # check subtree heights on either side
            left = getSubtreeHeight(root.left)
            right = getSubtreeHeight(root.right)
        
            # flip toggle
            if abs(left - right) > 1:
                self.balanced = False
            
            # return height of current subtree
            return 1 + max(left, right)

        getSubtreeHeight(root)
        return self.balanced
