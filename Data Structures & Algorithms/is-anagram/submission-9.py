class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        countS, countT = {}, {}

        for c in range(len(s)):
            countS[s[c]] = 1 + countS.get(s[c], 0)
        for c in range(len(t)):
            countT[t[c]] = 1 + countT.get(t[c], 0)

        return countS == countT