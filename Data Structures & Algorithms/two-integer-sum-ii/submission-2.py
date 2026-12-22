class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        #1) init two pointer
        l = 0
        r = len(numbers) - 1
        
        while l < r:
            #2) calculate current sum from pointer position
            curSum = numbers[l] + numbers[r]

            #3) move pointers depending on if curr sum is >, < or = to target
            if curSum > target:
                r -= 1
            elif curSum < target:
                l += 1
            else:
                return [l+1, r+1]
        
