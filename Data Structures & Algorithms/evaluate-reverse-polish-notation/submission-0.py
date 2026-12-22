class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        # Trick: stack

        # 1) Create stack
        stack = []

        # 2) Iterate through string
        for c in tokens:
            #4) Check operator to apply to two previous values
            #5) Then remove both values and push result onto stack
            if c == "+":
                stack.append(stack.pop() + stack.pop())
            elif c == "-":
                a, b = stack.pop(), stack.pop()
                stack.append(b - a)
            elif c == "*":
                stack.append(stack.pop() * stack.pop())
            elif c == "/":
                a, b = stack.pop(), stack.pop()
                stack.append(int(b / a)) # decimal -> int
            #3) Add values to stack
            else:
                stack.append(int(c))
        return stack[0]
