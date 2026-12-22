class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # Initialize two pointers:
        # 'l' is the left pointer starting at the beginning of the list.
        # 'r' is the right pointer starting at the end of the list.
        l, r = 0, len(heights) - 1
        
        # Variable to store the maximum area found during the iteration.
        res = 0

        # Loop until the two pointers meet.
        while l < r:
            # Calculate the area using the formula: min(height of the two pointers) * width.
            # Width is the distance between the two pointers: (r - l).
            area = min(heights[l], heights[r]) * (r - l)
            
            # Update the result if the current area is larger than the previous maximum area.
            res = max(res, area)

            # Move the pointer that has the smaller height.
            # This is because the area is limited by the shorter line,
            # so we try to find a potentially taller line by moving the smaller one.
            if heights[l] <= heights[r]:
                l += 1  # Move the left pointer to the right.
            else:
                r -= 1  # Move the right pointer to the left.

        # After the loop, return the maximum area found.
        return res
