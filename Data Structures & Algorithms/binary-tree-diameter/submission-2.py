# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.res = 0 # counter of diameter (this var is member of the class and not local to the 'dfs' function)

        # returns height of tree
        def dfs(curr):
            # return 0 if we reach null node
            if not curr: 
                return 0
            
            # get height of each subtree
            left = dfs(curr.left)
            right = dfs(curr.right)

            # check if curr diameter (heights added to each other) is larger than stored diameter and update it
            self.res = max(self.res, left + right)
            
            # return the max height
            return 1 + max(left, right)
        
        # call recursive definition starting from root
        dfs(root)

        # return max diameter
        return self.res
