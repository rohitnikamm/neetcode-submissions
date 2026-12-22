class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        dup = set()
        length = 0

        #1) Initialize right pointer to be changed continuously while looping through the string
        for r in range(len(s)):

            #2) If at duplicate char, slide window and remove char from set
            while s[r] in dup:
                dup.remove(s[l])
                l += 1

            #3) add rightmost char to set
            dup.add(s[r])

            #4) update with max length found
            length = max(length, r-l+1)

        return length
