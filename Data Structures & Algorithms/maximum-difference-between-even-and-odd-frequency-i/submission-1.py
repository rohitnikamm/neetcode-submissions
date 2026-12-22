class Solution:
    def maxDifference(self, s: str) -> int:
        # Approach: make a counter of chars in string 's'. subtract max odd freq from min even freq
        minVal = float('inf')
        maxVal = 0

        count = Counter(s)
        
        # set minVal and maxVal from counter value in hashmap
        for n in count.values():
            # if even check if smaller than minVal
            if n % 2 == 0:
                minVal = min(minVal, n)
            else:
                maxVal = max(maxVal, n)

        return maxVal-minVal
        
                


       
