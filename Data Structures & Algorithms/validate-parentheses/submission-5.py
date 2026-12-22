class Solution:
    def isValid(self, s: str) -> bool:
        # stack
        stack = []

        # hashmap
        matchingParenthesis = { ')':'(', 
                                '}':'{', 
                                ']':'[' }
        
        for c in s:
            # find a pair by checking hashmap
            if c in matchingParenthesis:

                # check if matching parenthesis is at top of stack
                if stack and matchingParenthesis[c] == stack[-1]:
                    
                    # pop top of stack
                    stack.pop()
                else:
                    return False

            else:
                # add to stack
                stack.append(c)

        if len(stack) > 0:
            return False
        else:
            return True

