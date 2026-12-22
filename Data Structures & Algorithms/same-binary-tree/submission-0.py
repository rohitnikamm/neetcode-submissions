# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # If both nodes are None, then they are the same (both are empty trees).
        if not p and not q:
            return True
        
        # If both nodes are not None, and their values are the same, 
        # recursively check their left and right subtrees.
        if p and q and p.val == q.val:
            return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
        
        # If one of the nodes is None (but not both), or their values don't match,
        # the trees are not the same.
        else:
            return False