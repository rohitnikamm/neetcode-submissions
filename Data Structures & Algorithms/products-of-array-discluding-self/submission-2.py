class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * len(nums) #res array created with val 1 of the length of nums

        for i in range(1, len(nums)): #at index i we store project of elements to left of i
            res[i] = res[i-1] * nums[i-1] #multiply value of res[i-1] (contains product of elements up to i-1) with element just before i
        
        postfix = 1 #will help calculate product of elements to left


        for i in range (len(nums)-1, -1, -1): #multiply current result with product of elements to its right
            
            #multiply currect res value (holds prefix product) by postfix (holds product of elements to right)
            res[i] *= postfix 
            #update postfix by multiplying it with nums[i] so it holds correct product for next iteration
            postfix *= nums[i]
        return res