class Solution:
    def maxArea(self, heights: List[int]) -> int:
        #1) Initialize pointers and max area holder
        l = 0
        r = len(heights) - 1
        res = 0

        while l < r:
            #2) Calculate area (height * width) for each position
            area = min(heights[l], heights[r]) * (r-l)
            res = max(res, area)

            #3) Move smallest pointers inward
            if heights[l] <= heights [r]:
                l += 1
            else:
                r -= 1
        return res