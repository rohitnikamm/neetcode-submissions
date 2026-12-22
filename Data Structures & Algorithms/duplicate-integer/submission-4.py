class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        #hashset
        contains = set() #create a set to store values we iterate through
        #loop through array
        for num in nums:
            if num in contains: #check if current value is in set
                return True #return true if current value is in set
            contains.add(num) #append num to set
        return False #return false if no values found in set which means it would reach this point

         