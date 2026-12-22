class Solution:
    def search(self, nums: List[int], target: int) -> int:
        #1) Create to pointers
        l, r = 0, len(nums)-1

        while l <= r:
            # 2) Calc middle
            m = l + ((r-l) // 2)
                
            # 3) Move pointer to middle depending on value's relationship to target
            if nums[m] > target:
                r = m - 1
            elif nums[m] < target:
                l = m + 1
            else: 
                return m

        return -1