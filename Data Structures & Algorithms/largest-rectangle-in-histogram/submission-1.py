class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        maxArea = 0
        stack = [] # pair: (index, height)

        for i, h in enumerate(heights):
            start = i #to keep track of if it can extend backwards
            # 2) Pop bar when h > h-1
            while stack and stack[-1][1] > h:
                index, height = stack.pop()
                # 3) Calc area of curr bars (and with possible extension)
                maxArea = max(maxArea, height * (i - index))
                # 4) Extend bar backwards
                start = index
            # 1) Keep track of current bars
            stack.append((start, h))
        
        # 5) calc area for bars in stack which are leftover (they can extend to the end)
        for i, h in stack: 
            maxArea = max(maxArea, h * (len(heights) - i))
        return maxArea