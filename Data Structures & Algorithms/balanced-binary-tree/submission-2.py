# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        # dfs bottom up approach

        def dfs(root):
            # empty tree base case
            if not root:
                return [True, 0] #second value is height

            # height of subtree
            left = dfs(root.left)
            right = dfs(root.right)

            # if whole tree is balanced (difference of heights - 1)
            isBalanced = (left[0] and right[0] and # ensure subtrees are balanced before evaluating if height shows its balanced
                        abs(left[1] - right[1]) <= 1)


            return [isBalanced, 1 + max(left[1], right[1])]

        # return boolean if its balanced
        return dfs(root)[0]