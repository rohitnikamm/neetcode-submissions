class Solution:
    def isValid(self, s: str) -> bool:
        #1) Create hashmap of parenthesis 
        stack = []
        closeToOpen = {')':'(', '}':'{', ']':'['}

        #2) Iterate through s
        for c in s:
            #4) If associated parenthesis exists in stack, remove paired parenthesis from top of stack
            if c in closeToOpen:
                if stack and stack[-1] == closeToOpen[c]:
                    stack.pop()
                else:
                    return False
            #3) Add value to stack if see an open parenthesis
            else:
                stack.append(c)

        #5) empty stack means all paired brackets found, otherwise brackets not closed properly
        return True if not stack else False