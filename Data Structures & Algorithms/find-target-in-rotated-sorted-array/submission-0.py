class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) -1

        while l <= r:
            m = (l+r) //2
            if target == nums[m]: #if mid is target
                return m

            #search left sorted portion
            if nums[l] <= nums[m]:
                if target > nums[m] or target < nums[l]: #target on right side
                    l = m + 1
                else:
                    r = m-1
            else: #search right sorted portion
                if target < nums[m] or target > nums[r]:
                    r = m -1
                else:
                    l = m + 1
        return -1