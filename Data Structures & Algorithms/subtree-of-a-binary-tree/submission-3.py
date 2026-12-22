# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    #STEP 2
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
    
        if not subRoot: return True #if t subtree is empty, then of course it can be a subtree of the other tree

        if not root: return False #t cannot be a subtree of s if s is empty.

        #since the two statements above did not catch the subtree at this point in the script
        #we will compare both of the trees
        if self.sameTree(root, subRoot): #check if both trees are the same and if they are return True
            return True

        return (self.isSubtree(root.left, subRoot) or #if they are not the same check if t is a subtree of left subtree of s and the opposite case
                self.isSubtree(root.right, subRoot))
                #if it is a subtree of either the left or right subtree of s return true
            

    #STEP 1: checks if trees are the same
    def sameTree(self, root, subRoot):
        if not root and not subRoot: #handles outlier case if both trees are empty
                            #are they equal? yes
            return True

        if root and subRoot and root.val == subRoot.val: #handles case if both trees are full and if their root node values equal each other.
            
            #if both left and right subtrees are the same then return value
            return (self.sameTree(root.left, subRoot.left) and #handles if left subtrees are same
                    self.sameTree(root.right, subRoot.right)) #handles if right subtrees are same

        #if it gets to this point in the script that means at least one of the trees
        # are empty and one is full...in which case they cannot be equal.
        return False