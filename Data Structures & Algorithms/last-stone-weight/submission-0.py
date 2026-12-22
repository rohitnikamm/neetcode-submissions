class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # Max heap to get max value
            # Will utilize a min heap but get smallest value by multiplying everything by -1
        stones = [-s for s in stones]
        heapq.heapify(stones)

        # Until we have more than one stone
        while len(stones) > 1:
            # Get the largest stones and take them out of heap
            firstLargest = heapq.heappop(stones)
            secondLargest = heapq.heappop(stones)

            # if second stone smaller than first (remember since its neg) then destroy second and take diff from first
            if secondLargest > firstLargest:
                diff = firstLargest - secondLargest
                heapq.heappush(stones, diff) #add diff to heap named stones
                
        # if stones empty
        stones.append(0)
        return abs(stones[0])