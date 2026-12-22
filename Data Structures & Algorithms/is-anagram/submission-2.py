class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        sSort, tSort = {}, {}

        for i in range(len(s)):
            sSort[s[i]] = 1 + sSort.get(s[i], 0)
            tSort[t[i]] = 1 + tSort.get(t[i], 0)
        return sSort == tSort
