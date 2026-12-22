class Solution:
    def findMin(self, nums: List[int]) -> int:
        # Rotated binary search
        l, r = 0, len(nums) - 1
        res = nums[0]

        while l <= r:            
            # If subarray alr sorted
            if nums[l] < nums[r]:
                res = min(res, nums[l])
                break
                
            m = (l + r) // 2
            res = min(res, nums[m])

            # If middle val is largest, then search right for smaller vals
            if nums[m] >= nums[l]:
                l = m + 1

            # Search to the left
            else:
                r = m - 1

        return res