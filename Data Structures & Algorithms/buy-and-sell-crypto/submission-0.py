class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Initialize a variable 'res' to store the maximum profit found so far.
        res = 0
        
        # Initialize 'lowest' to the first price in the list.
        # This will keep track of the lowest price seen so far.
        lowest = prices[0]
        
        # Loop through each price in the list.
        for price in prices:
            # If the current price is lower than 'lowest', update 'lowest'.
            # This ensures that we always have the minimum price to potentially buy at.
            if price < lowest:
                lowest = price
            
            # Calculate the potential profit by subtracting the lowest price from the current price.
            # Update 'res' if this profit is greater than the previous maximum profit.
            res = max(res, price - lowest)
        
        # After looping through all prices, return the maximum profit found.
        return res
