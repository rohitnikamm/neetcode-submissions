class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)

        for s in strs: #for each word in the string
            count = [0] * 26

            for c in s: #for each character in string
                count[ord(c)-ord("a")] += 1 #get pos of c in alphbet and add 1 to it to keep track of it
            res[tuple(count)].append(s) #turn count list into a touple and append string
        return res.values()