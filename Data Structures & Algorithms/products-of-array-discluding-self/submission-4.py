class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = []
        
        for i, n in enumerate(nums):
            prod = 1
            for j, n in enumerate(nums):
                if i == j:
                    continue
                prod *= nums[j] 
            output.append(prod)
        return output
