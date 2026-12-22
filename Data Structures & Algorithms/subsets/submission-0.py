class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []

        subset = []
        def dfs(i): 
            # Base case out of bounds
            if i >= len(nums):
                res.append(subset.copy())
                return

            # left node decision - include nums[i]
            subset.append(nums[i])
            dfs(i + 1) # recursively run dfs on next element
            
            # right node decision - DONT include nums[i]
            subset.pop() # pop element we just appended above
            dfs(i + 1)

        dfs(0)
        return res