class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        # iterate through first char in s and find it in t. if it exists increment both pointers, otherwise only increment t since it will always be longer. if we reach the end of s return True othwerwise we didnt find all the chars and return False
        i = 0
        j = 0

        # ensure both pointers stay in range of each string
        while i < len(s) and j < len(t):
            if (s[i] == t[j]):
                i += 1
                j += 1
            else:
                j += 1
        
        # check if reached end of string 's'
        if i == len(s):
            return True
        else:
            return False



