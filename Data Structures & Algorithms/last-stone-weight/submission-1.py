class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # convert list to heap
        maxHeap = [-x for x in stones]
        heapq.heapify(maxHeap)

        ### do until heap <= 1
        while len(maxHeap) >= 2:
            # pop top value into var
            stoneOne = heapq.heappop(maxHeap)
            # pop 2nd top value into var
            stoneTwo = heapq.heappop(maxHeap)


            # if stones == in weight continue
            if stoneOne == stoneTwo: 
                continue
            # otherwise get diff as var
            elif stoneOne < stoneTwo:
                pushVal = stoneOne - stoneTwo
            else:
                pushVal = stoneTwo - stoneOne

            # push single stone back into heap
            heapq.heappush(maxHeap, pushVal)

        # if len heap > 0 return heap[0] else return 0
        if len(maxHeap) == 1:
            return -maxHeap[0]
        else:
            return 0