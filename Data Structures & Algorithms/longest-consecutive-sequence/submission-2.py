class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        #1) place nums array into a set & initialize counter
        numSet = set(nums)
        longest = 0

        #2) Iterate through nums
        for n in nums:

            #3) Check if left neighbor exists(if it does its the start of a sequence)
            if ((n-1) not in numSet):
                currLength = 0

                #4) Check to see if consecutive values are in set
                while (n + currLength) in numSet:
                    currLength += 1

                #5) Get longest length of values
                longest = max(currLength, longest)
        
        return longest