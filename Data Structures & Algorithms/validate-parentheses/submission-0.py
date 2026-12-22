class Solution:
    def isValid(self, s: str) -> bool:
        Map = {')':'(', ']':'[', '}':'{'}
        stack = []

        for c in s:
            if c not in Map: #if open bracket add to stack
                stack.append(c)
                continue
            if not stack or stack[-1] != Map[c]: #if stack is empty or most recent bracket does not equal char in map
                return False
            stack.pop() #remove matching open bracket from current close bracket

        return not stack