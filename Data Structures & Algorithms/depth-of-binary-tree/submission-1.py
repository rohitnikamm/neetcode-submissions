# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:

        if not root: #if root is null return 0 as the max depth
            return 0

        #return the value of 1 plus the max Depth of each sub tree
        #ex: the ex1 from question has 2 subtrees with subtree value3 having 1 more. Therefore we would have 1 + 2 = 3 as the max depth
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))