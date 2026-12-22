class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        longest = 0

        for n in numSet:
            if (n-1) not in numSet: #if its the beginning of the consecutive sequence
                length = 1
                while (n+length) in numSet: #if the next number is greater than the previous increase length amount
                    length += 1
                longest = max(length, longest) #set longest equal to the longest consecutive sequence of integers
        return longest