class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # Turn nums list into heap
        heapq.heapify(nums)

        # Keep only k largest elements in nums
        for i in range(len(nums) - k):
            heapq.heappop(nums)
            k += 1

        # Pop the smallest value
        value = heapq.heappop(nums)

        return value
