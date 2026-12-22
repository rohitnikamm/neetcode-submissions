class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        #1) Ensure s1 is smaller than s2
        if len(s1) > len(s2):
            return False
        
        #2) Count chars in each str
        s1Count = [0] * 26
        s2Count = [0] * 26

        #3) Iterate through chars in s1 and first few chars of s2 to count chars
        for i in range(len(s1)):
            s1Count[ord(s1[i]) - ord('a')] += 1
            s2Count[ord(s2[i]) - ord('a')] += 1

        #4) initialize # of char matches
        matches = 0
        for i in range(26):
            #5) increment match if chars are same
            if s1Count[i] == s2Count[i]:
                matches += 1

        #6) Sliding window starting at end of s1 since we iterated earlier
        l = 0
        for r in range(len(s1), len(s2)):
            if matches == 26:
                return True

            index = ord(s2[r]) - ord('a')
            s2Count[index] += 1
            if s1Count[index] == s2Count[index]:
                matches += 1
            elif s1Count[index] + 1 == s2Count[index]:
                matches -= 1

            index = ord(s2[l]) - ord('a')
            s2Count[index] -= 1
            if s1Count[index] == s2Count[index]:
                matches += 1
            elif s1Count[index] - 1 == s2Count[index]:
                matches -= 1
            l += 1

        return matches == 26
             
            