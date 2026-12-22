class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        # Constructor func
        self.minHeap, self.k = nums, k

        # Turn array minHeap into a heap
        heapq.heapify(self.minHeap) 

        # Pop smallest values until heap is size k
        while len(self.minHeap) > k:
            heapq.heappop(self.minHeap)

    def add(self, val: int) -> int:
        # Add value to heap
        heapq.heappush(self.minHeap, val)
        if len(self.minHeap) > self.k:
            # Pop min val of heap
            heapq.heappop(self.minHeap)

        # Return min value of heap
        return self.minHeap[0]