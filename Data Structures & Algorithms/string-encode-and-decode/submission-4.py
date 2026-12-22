class Solution:

    def encode(self, strs: List[str]) -> str:
        #make a mega string
        res = ""
        for s in strs:
            res += str(len(s)) + '#' + s
        return res


    def decode(self, s: str) -> List[str]:
        res = []
        i = 0

        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1
            #hold length of string
            length = int(s[i:j])
            #highlight lenght of str
            i = j + 1
            j = i + length
            #append highlighted values
            res.append(s[i:j])
            #reset i to end
            i = j
        return res