class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res = []

        for i in range(len(nums) - k + 1):  # i = start of window
            window = nums[i:i + k]         # current window
            res.append(max(window))        # max in the window

        return res
