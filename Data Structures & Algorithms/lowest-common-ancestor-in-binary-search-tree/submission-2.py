# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        cur = root

        while cur: 

            if p.val > cur.val and q.val > cur.val:
                cur = cur.right

            elif p.val < cur.val and q.val < cur.val:
                cur = cur.left

            else: #if both q and p are not > or < curr val that means that the node split into two subtrees so the cur value is the LCA so we return it
                return cur
