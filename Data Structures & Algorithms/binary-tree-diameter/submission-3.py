# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # create member var of this class
        self.res = 0
        
        # recursively return height
        def dfs(curr):
            if not curr:
                return 0

            # height from left and right subtree
            left = dfs(curr.left)
            right = dfs(curr.right)

            # update res with max diameter
            self.res = max(self.res, left + right)
            
            # return curr height
            return 1 + max(left, right)


        dfs(root)
    
        # return max diameter
        return self.res