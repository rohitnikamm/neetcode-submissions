class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}

        for i, n in enumerate(nums):
            diff = target - n

            # look for diff in hashmap, return index vals
            if diff in hashmap:
                return [hashmap[diff], i]

            # key = number; value = index
            hashmap[n] = i
