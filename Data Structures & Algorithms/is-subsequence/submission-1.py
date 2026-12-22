class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        # iterate through first char in s and find it in t. if it exists go to next char in s.
        i = 0
        j = 0

        while i < len(s) and j < len(t):

            if (s[i] == t[j]):
                i += 1
                j += 1
            else:
                j += 1
            
        if i == len(s):
            return True
        else:
            return False



