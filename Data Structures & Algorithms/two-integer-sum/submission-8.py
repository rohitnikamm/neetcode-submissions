class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        containsDiff = {}

        for i, n in enumerate(nums):
            diff = target - n

            if diff in containsDiff:
                return [containsDiff[diff], i]
            containsDiff[n] = i