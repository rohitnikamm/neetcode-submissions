# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = [] #initialize an array for the result
        
        q = collections.deque()#create the queue to store nodes
        q.append(root)#initilize root node as the first value in the queue

        while q: #run BFS on every value while q is not empty
            qLen = len(q) #create variable to store the length of the queue which will be based off the # of nodes in tree

            level = [] #create a sublist for each level which we will later add to final list res[]

            #loop through every value in the q
            for i in range(qLen):
                #remove front node from queue so it is empty again (first in first out)
                #take the value of the node we just popped and set it equal to "node"
                node = q.popleft()

                #if the node is non empty we will append it to its sublist
                if node:
                    #append node itself to the sublist
                    level.append(node.val)
                    #We now append its children to the queue
                    q.append(node.left)
                    q.append(node.right)

            #add sublist to the result only if it is non empty
            if level:
                res.append(level)

        #return the final list containing all the sublists
        return res

                