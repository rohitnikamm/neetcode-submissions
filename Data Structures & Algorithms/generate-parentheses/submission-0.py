class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        # Trick: brute force / backtracking

        # Only add open paranthesis if open count < n
        # Only add closing paranthesis if close < open
        # Valid IF open == closed == n

        stack = []
        res = []

        def backtrack(openN, closedN):
            # If valid then print complete string
            if openN == closedN == n:
                res.append( "".join(stack) )
                return
            
            # add open paranthesis
            if openN < n:
                stack.append('(')
                backtrack(openN + 1, closedN)
                stack.pop() # explore other combinations

            # add closed paranthesis
            if closedN < openN:
                stack.append(')')
                backtrack(openN, closedN + 1)
                stack.pop() 

        #1) Call backtrack function        
        backtrack(0, 0)
        return res