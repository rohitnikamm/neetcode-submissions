class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): #check if strings are same size
            return False

        #hashmap
        containsS = {} #hashmap S
        containsT = {} 

        for i, c in enumerate(s):
            containsS[c] = 1 + containsS.get(c, 0)

        for i, c in enumerate(t):
            containsT[c] = 1 + containsT.get(c, 0)

        #check to see if hashmaps are equal
        return containsS == containsT