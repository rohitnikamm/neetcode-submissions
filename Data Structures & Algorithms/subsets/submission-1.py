class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        # go through nums one val at time, make a tree for the val and vals before it (diff options)
        res = []
        subset = []
        
        def backtrack(i):
            # 1) return case when res is full
            if i >= len(nums):
                res.append(subset.copy())
                return

            # 2) choices - include the number or do not include the number

            # Include curr number
            subset.append(nums[i])
            backtrack(i + 1)

            # Exclure curr number
            subset.pop()
            backtrack(i + 1)

        backtrack(0)
        return res