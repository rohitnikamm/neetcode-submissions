class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # maxHeap
        nums = [-n for n in nums]
        heapq.heapify(nums)

        # pop k-1 largest values
        while k > 1:
            heapq.heappop(nums)
            k -= 1
        
        # final largest value popped is kth largest
        res = heapq.heappop(nums)
        
        return -(res)