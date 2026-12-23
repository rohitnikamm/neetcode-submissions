# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # find subroot head in root based off its value since its organized
        # when subroot head is found, check if trees are same
        # if subroot head not found return False


        # 1) find subroot node in root
        def dfs(root, subRoot):
            # base case
            if not subRoot:
                return True
            if not root:
                return False

            # if val equal check if trees are the same
            isSame = isSameTree(root, subRoot)
         
            # otherwise check if subtrees contain it
            left = dfs(root.left, subRoot)
            right = dfs(root.right, subRoot)
            return isSame or left or right

    
        
        # check if trees are same
        def isSameTree(root, subRoot):
            # base case
            if not root and not subRoot:
                return True
            if not root or not subRoot:
                return False

            # check if nodes are equal
            if (root.val == subRoot.val):
                left = isSameTree(root.left, subRoot.left)
                right = isSameTree(root.right, subRoot.right)
                return left and right

            # return case
            return False
        
        return dfs(root, subRoot)