class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums)-1
        res = nums[0]

        while l <= r:
            if nums[l] <= nums[r]: #if array already sorted
                res = min(res, nums[l])
                break
                
            m = (l+r) // 2#find m
            res = min(res, nums[m]) #update min 

            if nums[m] >= nums[l]: #if m > l value ex: [3,4,5,6,1,2] m=5
                l = m+1 #search right
            else:
                r = m-1 #search left
        return res