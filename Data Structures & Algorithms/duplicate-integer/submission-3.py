class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hashset = set()

        for n in nums:
            if n in hashset: #if duplicated return True
                return True
            hashset.add(n)
        return False #if not duplicated return False