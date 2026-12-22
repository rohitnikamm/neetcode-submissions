# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # traverse the root till you get to subroot
        # compare subtree of root to subroot and return false if they are not identical

        # base case: if we get an empty subtree, its a subtree of any tree
        if not subRoot:
            return True

        # check if subtrees are the same
        def sameTree(root, subRoot):
            # compare node to subroot
            if not root and not subRoot:
                return True

            if root and subRoot and root.val == subRoot.val:
                left = sameTree(root.left, subRoot.left)
                right = sameTree(root.right, subRoot.right)
                return left and right

            else:
                return False

        # check if subtree exists
        def traverse(root, subRoot):
            if not root:
                return False
                
            # if subtrees equal return True
            if sameTree(root, subRoot):
                return True
            
            # otherwise keep traversing
            left = traverse(root.left, subRoot)
            right = traverse(root.right, subRoot)

            # return if we find subtree in either left or right subtree
            return left or right

        return traverse(root, subRoot)
