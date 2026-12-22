class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # Initialize the result list that will hold all the triplets that sum to zero.
        res = []
        
        # Sort the input array to facilitate the two-pointer approach.
        nums.sort()

        # Iterate through the sorted array using the index 'i' and the element 'a'.
        for i, a in enumerate(nums):
            # Since the array is sorted, if the current number 'a' is greater than 0,
            # there is no way to find three numbers that sum to zero, so we can stop.
            if a > 0:
                break

            # Skip duplicates: If this number is the same as the previous one (to avoid repeating results),
            # continue to the next iteration.
            if i > 0 and a == nums[i - 1]:
                continue

            # Initialize two pointers:
            # 'l' starts just after 'i' and moves to the right.
            # 'r' starts at the end of the array and moves to the left.
            l, r = i + 1, len(nums) - 1

            # Loop while the two pointers do not cross each other.
            while l < r:
                # Calculate the sum of the current triplet: 'a', 'nums[l]', and 'nums[r]'.
                threeSum = a + nums[l] + nums[r]

                # If the sum is greater than 0, we need to decrease the sum, so we move the right pointer 'r' to the left.
                if threeSum > 0:
                    r -= 1
                # If the sum is less than 0, we need to increase the sum, so we move the left pointer 'l' to the right.
                elif threeSum < 0:
                    l += 1
                # If the sum equals 0, we've found a valid triplet.
                else:
                    # Add the triplet to the result list.
                    res.append([a, nums[l], nums[r]])

                    # Move both pointers to explore other potential solutions.
                    l += 1
                    r -= 1

                    # Skip duplicates: If the next number on the left pointer is the same as the previous one,
                    # move the left pointer to the right to avoid counting the same triplet.
                    while nums[l] == nums[l - 1] and l < r:
                        l += 1

        # After the loop finishes, return the list of triplets.
        return res
