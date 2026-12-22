class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list) #create default dict to auto craft values for nonexistent keys
        for s in strs: #iterate through input
            sortedS = ''.join(sorted(s)) #sort each character and join them back together as str
            res[sortedS].append(s) #sorted string is the key to all anagrams of s
        return list(res.values())