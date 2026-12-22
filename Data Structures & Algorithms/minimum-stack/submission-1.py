class MinStack:
    # Trick:
    # One stack to keep track of values we added
    # Another stack to keep track of minValue at any point in stack

    def __init__(self):
        # Initialize stacks as array
        self.stack = []
        self.minStack = []

    def push(self, val: int) -> None:
        self.stack.append(val)

        # Take min of input val and top of minStack and append it to minStack
        val = min(val, self.minStack[-1] if self.minStack else val)
        self.minStack.append(val)

    def pop(self) -> None:
        self.stack.pop()
        self.minStack.pop()

    def top(self) -> int:
        # Return top of stack
        return self.stack[-1]

    def getMin(self) -> int: 
        # Return top of minStack     
        return self.minStack[-1]