class Solution:

    def encode(self, strs: List[str]) -> str:
        res = "" #where we would store our result
        for s in strs: #add delimiter for each string to result and then add string
            res += str(len(s)) + '#' + s #
        return res

    def decode(self, s: str) -> List[str]:
        res = [] #our result is going to be a list
        i = 0

        while i < len(s): #iterate through str
            #two pointers
            j = i

            while s[j] != '#':
                j += 1 #incrememnt j till we find delimiter
            length = int(s[i:j]) #this would get the int from str indicating the length of the string

            #append strings to res
            res.append(s[j+1 : j+1+length]) #append from first char in string to the length of the str

            i = j+1+length #increment i
        return res