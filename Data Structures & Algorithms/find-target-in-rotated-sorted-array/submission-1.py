class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) -1

        while l <= r:
            m = (l+r) //2
            if target == nums[m]: #if mid is target
                return m

            #search right sorted portion if target > m value or less than left most value
            if nums[l] <= nums[m]:
                if target > nums[m] or target < nums[l]:
                    l = m + 1
                else:
                    r = m-1
            else: #search left sorted portion if target is less than m value or greater than right most value
                if target < nums[m] or target > nums[r]:
                    r = m -1
                else: 
                    l = m + 1
        return -1