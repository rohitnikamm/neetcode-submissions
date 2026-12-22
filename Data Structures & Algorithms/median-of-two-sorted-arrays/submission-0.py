class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        res = nums1 + nums2
        res.sort()

        l = 0
        r = len(res) - 1
        m = (l + r) // 2

        # Binary search
        if (len(res) % 2 != 0):
            return float(res[m])
        else:
            return float((res[m] + res[m+1]) / 2)


