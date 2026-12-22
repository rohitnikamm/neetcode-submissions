class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # 1) Binary search through min:max value of piles
        l, r = 1, max(piles)
        res = r

        while l <= r:
            k = (l + r) // 2 #get middle val
            hours = 0

            for p in piles:
                hours += math.ceil(p / k) #keep track of eating rate per pile
        
            # 2) Check if k (bannana/hr) is < h and update res with smallest value
            if hours <= h:
                res = min(res, k)
                
                # 3) Update search area
                r = k - 1 #search left side
            else: 
                l = k + 1 #search right side
            
        return res