class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # Iterate through points and calculate distance to origin
        minHeap = []
        for x, y in points:
            dist = (x ** 2) + (y ** 2)

            # Place distance value in front of the coords in the subarrays
            minHeap.append([dist, x, y])

        # Heapify the list
        heapq.heapify(minHeap) 
        
        # Pop smallest distances k times and append coords to res
        res = []
        while k > 0:
            dist, x, y = heapq.heappop(minHeap)
            res.append([x, y])
            k -= 1
        
        # Return popped results
        return res
