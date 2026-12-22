class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # convert list to heap
        maxHeap = [-x for x in stones]
        heapq.heapify(maxHeap)

        ### do until heap has one or less values
        while len(maxHeap) > 1:
            # pop top value into var
            stoneOne = heapq.heappop(maxHeap)
            # pop 2nd top value into var
            stoneTwo = heapq.heappop(maxHeap)


            # if stones == in weight continue otherwise get diff as var
            if stoneOne < stoneTwo:
                pushVal = stoneOne - stoneTwo
                # push single stone back into heap
                heapq.heappush(maxHeap, pushVal)

        # if len heap == 0 we will return 0 otherwise we will return top of maxHeap
        maxHeap.append(0)
        return abs(maxHeap[0])