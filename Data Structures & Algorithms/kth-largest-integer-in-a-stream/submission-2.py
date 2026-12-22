class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        # create heap to sort values
        self.k = k
        self.minHeap = []

        for n in nums:
            heapq.heappush(self.minHeap, n)

            # cut out values if heap grows > len k
            if len(self.minHeap) > self.k:
                heapq.heappop(self.minHeap)


    def add(self, val: int) -> int:
        # add val to heap
        heapq.heappush(self.minHeap, val)

        # ensure heap is of proper length k
        if len(self.minHeap) > self.k:
            heapq.heappop(self.minHeap)
        
        # return top of min-heap
        return self.minHeap[0]


#If list: 12345

#maxheap = 54321
#minheap = 12345
#size of heap should be K and we return top of minHeap