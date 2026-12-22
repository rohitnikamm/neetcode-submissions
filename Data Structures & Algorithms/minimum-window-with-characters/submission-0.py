class Solution:
    def minWindow(self, s: str, t: str) -> str:
        #1) Handle empty substring edgecase
        if t == "":
            return ""

        #2) Initialize hashmaps for substring count and curr window
        countT = {}
        currWindow = {}

        #3) Create hashmap of chars in T
        for c in t:
            countT[c] = 1 + countT.get(c, 0)

        #4) Create counter for # of chars we have vs need
        have = 0
        need = len(countT)

        # set result and result length
        res = [-1, -1]
        resLen = float("infinity")
        l=0
        #5) Iterate through every character in s
        for r in range(len(s)):
            c = s[r]

            #6) Count chars in curr window
            currWindow[c] = 1 + currWindow.get(c, 0)

            if c in countT and currWindow[c] == countT[c]:
                have += 1

            while have == need:
                #7) Update our result
                if (r-l+1) < resLen:
                    res = [l, r]
                    resLen = (r-l+1)

                #8) Move left pointer up
                currWindow[s[l]] -= 1
                if s[l] in countT and currWindow[s[l]] < countT[s[l]]:
                    have -= 1
                l += 1

        l, r = res
        #9) Return result if it exists
        return s[l:r+1] if resLen != float("infinity") else ""