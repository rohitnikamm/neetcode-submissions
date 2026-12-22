class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        # pointer at nums2 checks if num exists in nums1, if so extend pointer to right and check again with nums1. add to seperate array. 

        return list(set(nums1).intersection(nums2))