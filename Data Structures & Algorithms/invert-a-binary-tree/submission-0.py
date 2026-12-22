# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:

        if not root: #if root is null we return null and do not have to continue
            return None
        
        #swap the children nodes
        tmp = root.left #store left in temp variable
        root.left = root.right #replace left with right node
        root.right = tmp #replace right with left tmp variable

        #recursively invert the left subtree
        self.invertTree(root.left)
        #recursively invert the right subtree
        self.invertTree(root.right)

        #return root of the final inverted tree
        return root

        