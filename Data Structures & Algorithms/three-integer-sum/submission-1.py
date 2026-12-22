class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        #1) sort input array
        res = []
        nums.sort()

        for i, a in enumerate(nums):
        #2) Check if value is a duplicate and not the first val, continue
            if i > 0 and a == nums[i-1]:
                continue 
        
            l = i + 1
            r = len(nums) - 1
            #3) Solve as if its two sum with other two pointers
            while l < r:
                threeSum = a + nums[l] + nums[r]
                if threeSum > 0:
                    r -= 1
                elif threeSum < 0:
                    l += 1
                else: 
                    #4) if == 0, append values to res and move pointers
                    res.append([a, nums[l], nums[r]])
                    l += 1
                    r -= 1

                    #5) if duplicate value increment l + 1
                    while nums[l] == nums[l-1] and l < r:
                        l += 1

        return res
       