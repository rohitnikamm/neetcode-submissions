class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        # Approach: a map of a number with its counter compared to n/2

        hashmap = defaultdict(int) # use default dict so we start with 0

        for n in nums:
            hashmap[n] += 1 # key = n; value = counter

        return max(hashmap, key=hashmap.get) # return the key with the largest value

