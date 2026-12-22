class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        # hashmap not hashset
        sHashmap = defaultdict(int) #sets counter to default to 0
        cHashmap = defaultdict(int)

        for c in s:
            sHashmap[c] += 1

        for c in t:
            cHashmap[c] += 1

        return sHashmap == cHashmap
        
