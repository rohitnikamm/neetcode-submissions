class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = [] #pair of temp, index

        for i, t in enumerate(temperatures):
            while stack and t > stack[-1][0]: #while stack has values and current temp greater than top of stack
                stackT, stackInd = stack.pop() #pop recent value from stack
                res[stackInd] = i - stackInd # find diff from current index and stackIndex and set it into res
            stack.append((t, i)) #append temp and index we are currently traversing through since it is smaller than value at top of stack
        return res #return res

