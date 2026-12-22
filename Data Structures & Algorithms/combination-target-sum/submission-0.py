class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        # Backtracking - Decision Tree
        res = []


        def dfs(i, curr, total):
            # if result found, append combination to result
            if total == target:
                res.append(curr.copy())
                return
            
            # if i is out of bounds
            if i >= len(nums) or total > target:
                return

            # decision 1: include values at nums[i]
            curr.append(nums[i])
            dfs(i, curr, total + nums[i])

            # decision 2: never include candidate and clean up append
            curr.pop()
            dfs(i + 1, curr, total)
        
        dfs(0, [], 0)
        return res