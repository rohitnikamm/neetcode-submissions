class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        res = defaultdict(list)

        #sort each string seperately
        for s in strs:
            count = [0] * 26

            for c in s:
                count[ord(c) - ord("a")] += 1 #subtract ascii value of c by a to get c's characters and count it
            res[tuple(count)].append(s) #key: 2a, 3b etc. Value: string

        return list(res.values())