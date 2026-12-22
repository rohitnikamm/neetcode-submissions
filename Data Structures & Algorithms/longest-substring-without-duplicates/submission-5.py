class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # Idea: one pointer at beginning, next pointer increments till reaches duplicate char in window. when duplicate char is detected, move l up to refresh the window

        if len(s) == 0:
            return 0

        hashset = set()
        l = 0
        r = 0
        counter = 0

        while r < len(s):
            # if we detect same char twice in window bump l up
            if s[r] in hashset:
                hashset.remove(s[l])
                l += 1

            # increment r and counter
            else:
                hashset.add(s[r])
                counter = max(counter, (r-l) + 1)
                r += 1
                
        return counter
            


 