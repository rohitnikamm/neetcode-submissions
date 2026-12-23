# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # simulataneous dfs and compare nodes

        def dfs(p, q):
            # base cases
            if not p and not q:
                print("null check equal")
                return True
            if not p or not q:
                print("null check false")
                return False
            
            if p.val == q.val:
                print("equal:", p.val, q.val)
                # recursive check children
                left = dfs(p.left, q.left)
                right = dfs(p.right, q.right)
                return left and right
            
            print("not equal:", p.val, q.val)
            return False

        return dfs(p, q)
        


