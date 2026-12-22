class Solution:
    def maxDifference(self, s: str) -> int:
        # Approach: make a counter of chars in string 's'. subtract max odd freq from min even freq

        hashmap = defaultdict(int)
        minVal = float('inf')
        maxVal = 0

        # make counter from string
        for c in s:
            hashmap[c] += 1 # key: char, value: counter
        
        # set minVal and maxVal from counter value in hashmap
        for n in hashmap.values():
            # if even check if smaller than minVal
            if n % 2 == 0:
                minVal = min(minVal, n)
            else:
                maxVal = max(maxVal, n)

        return maxVal-minVal
        
                


       
