# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # verify curr node p equals curr node q
        # if true continue to left and right subtrees recursively
        # if not return False


        def dfs(p, q):
            # handle base cases
            if p is None and q is None:
                return True

            if p is None or q is None:
                return False

            # if root nodes are equal, check children nodes and see if they are same, otherwise automatically return False
            if p.val == q.val:
                left = dfs(p.left, q.left)
                right = dfs(p.right, q.right)
            else:
                return False

            # return boolean on if subtrees are same
            return left and right

        # return recursive tree check
        return dfs(p, q)