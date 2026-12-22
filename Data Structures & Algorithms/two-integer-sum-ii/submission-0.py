class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l, r = 0, len(numbers) - 1 #initialize two pointers, one in beginning and one at end of numbers

        while l < r: #while two pointers have not met move pointers inward to find solution

            curSum = numbers[l] + numbers[r] #curSum is the value of left pointer value + right pointer value

            if curSum > target: #if the current Sum value is larger than target then move the right pointer down
                r -= 1
            elif curSum < target: #if the current Sum value is smaller than target then move the left pointer up
                l += 1
            else: #if curSum == target return index + 1 (to equal the act value l and r pointers)
                return [l+1, r+1]