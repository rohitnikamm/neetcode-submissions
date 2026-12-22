class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}

        for i in range(len(nums)):
            diff = target - nums[i]

            # look for diff in hashmap, return index vals
            if diff in hashmap:
                return [hashmap[diff], i]

            # key = number; value = index
            hashmap[nums[i]] = i
