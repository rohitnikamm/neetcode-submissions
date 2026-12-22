class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # Stack
        # Find point of intersection to determin # of car fleets
        #   If intersects, pop from stack and compare next value to stack

        # 1) Create array of pairs
        pair = [[p, s] for p, s in zip(position, speed)]
        
        stack = []
        # 2) Iterate through sorted array of pairs in reverse order
        for p, s in sorted(pair)[::-1]:
            # 3) Calc time to target
            stack.append((target - p) / s)

            #4) Check for overlaps from top of stack, signifying a collision
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop() # 5) Decrease number of car fleets
        
        #6) Return number of fleets
        return len(stack)