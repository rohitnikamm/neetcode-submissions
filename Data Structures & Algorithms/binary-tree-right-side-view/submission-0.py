# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        #initialize result array
        res = []
        #initialize a queue with the first value being the first root node
        q = collections.deque([root])

        #while q is non empty it means we can pop elements fromt the queue
        while q:
            #get node which is located on the right side (in queue) and set it to null for now
            rightSide = None

            #write the current length of the queue at the given level it is at 
            #(since it is cleared before it moves onto the next level, the length will adjust based on its traversal down the levels)
            qLen = len(q)

            #go through every element in the queue
            for i in range(qLen): 
                #pop each element from the left (remember we add child nodes on the right)
                #set node equal to the value we popped on the left
                node = q.popleft()

                #if the node is not null
                if node:
                    #update rightSide to the node we mentioned earlier (the one we just popped)
                    #   because we will be adding this right node to the final resulting array array
                    rightSide = node

                    #before we add node to res, we will add its children to the q
                    q.append(node.left) #we add left node before right node because remember we pop from the left and we will take res node from right
                    q.append(node.right)
            
            #atp we have taken every node at current level and popped it and added its children to q
            #   we also stored the right most node in that level and stored it in rightSide

            #Verify that rightSide is non null and then -
            #   - append the rightSide node value we popped earlier to result array
            if rightSide:
                res.append(rightSide.val)

        #return result arrau
        return res

