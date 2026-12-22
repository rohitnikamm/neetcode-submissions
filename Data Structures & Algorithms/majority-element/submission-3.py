class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        # Approach: a map of a number with its counter and return largest val
        count = Counter(nums)
        return max(count, key=count.get) # return the key with the largest value

