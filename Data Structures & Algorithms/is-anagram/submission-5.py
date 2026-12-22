class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): #check if strings are same size
            return False

        #hashmap
        containsS = {} #hashmap S
        containsT = {} 

        #use a range for loop to create key value pairs
        for i in range(len(s)):
            #key = char & value = amount
            #for each key s[i] (would be a char) increment the value (int) if it exists
            containsS[s[i]] = 1 + containsS.get(s[i], 0) #get key and if it doesnt exist set it to default value...
                                # ...then add value for each char found
            containsT[t[i]] = 1 + containsT.get(t[i], 0)

        #check to see if hashmaps are equal
        return containsS == containsT