class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        # iterate through array and check if value is valid or not. if its not valid increment k and adjust position of the invalid value to front 

        k = 0 # number of non valid elements in array
        for i, _ in enumerate(nums):
            # check if n is valid or not
            if nums[i] != val:
                nums[k] = nums[i] # if n is not valid then push it to front
                k += 1 # if n not equal to val then increment k
            print(nums)

        return k