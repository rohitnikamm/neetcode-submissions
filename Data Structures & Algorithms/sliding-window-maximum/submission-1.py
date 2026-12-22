class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        # Value at front(rightmost) of deque will always be largest therefore place it in output

        #1) Init pointers, output array, and deque
        output = []
        q = deque() # stores indices
        l = 0
        r = 0

        while r < len(nums):

            #2) If new value larger than right of deque, pop the right most value in deque, then append new val
            while q and nums[q[-1]] < nums[r]:
                q.pop()
            q.append(r)

            #3) If leftmost val out of bounds, remove it from window
            if l > q[0]:
                q.popleft()
            
            #4) If window bigger than size k, get max value of queue and increment left pointer
            if (r + 1) >= k:
                output.append(nums[q[0]])
                l += 1
            r += 1

        return output