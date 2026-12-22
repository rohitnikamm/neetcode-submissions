class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # Max heap & queue
        
        # Count of chars in maxHeap
        count = Counter(tasks)
        maxHeap = [-c for c in count.values()] # make values negative
        heapq.heapify(maxHeap)

        time = 0
        q = deque() # pai of [-c, idleTime]

        # Pop max value, decrement it, and add it as well as the current time + idle time to queue
        while maxHeap or q:
            time += 1

            if maxHeap:
                c = 1 + heapq.heappop(maxHeap)
                if c:
                    q.append([c, time + n])

            # If time = idle time in queue, add its value back to the maxHeap
            if q and q[0][1] == time: # idle time of first value in q
                heapq.heappush(maxHeap, q.popleft()[0])

        return time