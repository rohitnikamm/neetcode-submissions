class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums) #creates a set with nums in it (no duplicates)
        longest = 0

        for n in nums:
            #check for left neighbor to see if its start of a sequence
            if ((n-1) not in numSet):
                currLength = 0
                
                while (n + currLength) in numSet:
                    currLength += 1

                longest = max(currLength, longest)

        return longest
