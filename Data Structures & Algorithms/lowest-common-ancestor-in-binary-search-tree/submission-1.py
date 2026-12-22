# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        cur = root #we start at root node

        while cur: #we are continuing till we find a result since p and q are guaranteed to exist in input tree
        
            #if p value and q value are greater than than root node, we explore right subtree
            if p.val > cur.val and q.val > cur.val:
                #update current pointer to right subtree node
                cur = cur.right

            #if p value and q value are smaller than root node, we explore left subtree
            elif p.val < cur.val and q.val < cur.val:
                #update current pointer to left subtree node
                cur = cur.left
                
            #if p value and q value split into diff subtrees/sub nodes, that means we have found our LCA so just return the current node itself
            else:
                return cur
        