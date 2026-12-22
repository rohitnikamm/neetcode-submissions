# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.balance = True
                
        def dfs(curr):
            # base case
            if not curr:
                return 0
            
            # get height of left and right subtree
            left = dfs(curr.left)
            right = dfs(curr.right)

            # check if curr node is balanced otherwise update balanced to false
            if abs(left - right) > 1:
                self.balance = False

            # return height
            return 1 + max(left, right)

        dfs(root)
        
        return self.balance
        