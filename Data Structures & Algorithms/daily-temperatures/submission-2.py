class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # Stack
        # 1) Initialize stacks
        res = [0] * len(temperatures)
        stack = [] # contains pairs (temp, index)

        # 2) Iterate through temps array
        for i, t in enumerate(temperatures):
            # 4) If curr val larges: put index diff in res, pop top value from stack, and add t to top of stack
            while stack and t > stack[-1][0]:
                stackT, stackInd = stack.pop()
                res[stackInd] = i - stackInd #curr index - top of stack index
            # 3) Add temp, index pairs to stack
            stack.append([t, i])
        return res