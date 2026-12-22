class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #1) Initialize pointers and difference counter
        l = 0
        r = 1
        biggestDiff = 0

        while r < len(prices):
            if prices[l] < prices[r]:
                #2) While left value smaller than right, calculate difference and update max difference
                diff = prices[r] - prices[l]
                biggestDiff = max(biggestDiff, diff) 
            else:
                #3) if left value bigger than right, move left pointer up to right
                l = r
            
            #4) Increment right pointer regardless
            r += 1    
        return biggestDiff

            