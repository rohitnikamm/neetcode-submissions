class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # repeating number: last num - 1 == first num + 1
        slow, fast = 0, 0

        # 1) Find where slow and fast intersect
        while True:
            slow = nums[slow] # same as slow = slow.next
            fast = nums[nums[fast]] # fast = fast.next.next
            if slow == fast:
                break

        slow2 = 0
        # 2) Increment both slow pointers till they intersect
        while True:
            slow = nums[slow]
            slow2 = nums[slow2]
            if slow == slow2:
                return slow
            