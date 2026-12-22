class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # Rotated binary search
        l, r = 0, len(nums) - 1

        while l <= r:
            m = (l + r) // 2
            if target == nums[m]:
                return m

            # were in left sorted portion
            if nums[l] <= nums[m]:
                # Sorted Section Search 
                # Search right portion of whole array
                if target > nums[m] or target < nums[l]:
                    l = m + 1
                # Search left
                else:
                    r = m - 1
                
            # were in right sorted portion
            else:
                # Search left portion of whole array
                if target < nums[m] or target > nums[r]:
                    r = m - 1
                # Search right
                else:
                    l = m + 1
            
        return -1

