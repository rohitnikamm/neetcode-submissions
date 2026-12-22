class Solution:
    def trap(self, height: List[int]) -> int:
        #0) Edge case: If input is empty return 0
        if not height:
            return 0

        #1) initialize pointers + maxValue for pointers
        l = 0
        r = len(height) - 1

        leftMax = height[l] 
        rightMax = height[r]
        res = 0

        #2) Increment pointers based off smaller value
        while l < r:
            if leftMax < rightMax:
                l += 1
                
                #3) Figure out unit of water storable at current height
                leftMax = max(leftMax, height[l])
                res += leftMax - height[l]
            else:
                r -= 1
                rightMax = max(rightMax, height[r])
                res += rightMax - height[r]

        return res