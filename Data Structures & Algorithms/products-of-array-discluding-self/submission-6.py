class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #1) Initialize array with default values
        res = [1] * (len(nums))

        #2) Apply prefix to res and update prefix value
        prefix = 1
        for i in range(len(nums)):
            res[i] = prefix
            prefix *= nums[i]

        #3) Apply postfix to res (in reverse) and update postfix value
        postfix = 1
        for i in range(len(nums)-1, -1, -1):
            res[i] *= postfix
            postfix *= nums[i]
        
        return res