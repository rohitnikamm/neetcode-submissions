# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # Recursive dfs

        # Base case: if both arrays are null
        if not preorder or not inorder:
            return None

        # Create root of tree from first val in Preorder
        root = TreeNode(preorder[0])

        # Find the position of root within Inorder
        mid = inorder.index(preorder[0])

        # Build left subtree using the quantity of nodes from beginnign to mid
        root.left = self.buildTree(preorder[1:mid + 1], inorder[:mid]) # non inclusive for second element
        root.right = self.buildTree(preorder[mid + 1:], inorder[mid + 1:])

        return root