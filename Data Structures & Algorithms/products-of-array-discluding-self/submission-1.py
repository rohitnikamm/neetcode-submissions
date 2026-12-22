class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # Initialize the result array with 1s, having the same length as the input list 'nums'.
        # The result array 'res' will hold the products of all elements except the current element.
        res = [1] * len(nums)

        # First pass: Calculate prefix products for each element.
        # For each element at index i, we will store the product of all elements to its left.
        for i in range(1, len(nums)):
            # res[i] holds the product of all previous elements to the left of i.
            # Multiply the value at res[i-1] (product of elements up to i-1) by nums[i-1] (element just before i).
            res[i] = res[i-1] * nums[i-1]

        # Initialize postfix to 1, which will help calculate the product of elements to the right.
        postfix = 1

        # Second pass: Calculate postfix products for each element and multiply it with the prefix product already in res.
        # We go backwards through the array, multiplying the current result by the product of elements to its right.
        for i in range(len(nums)-1, -1, -1):
            # Multiply the current value in res (which holds the prefix product) by the postfix (which holds the product of elements to the right).
            res[i] *= postfix
            # Update the postfix by multiplying it with nums[i], so it holds the correct product for the next iteration.
            postfix *= nums[i]

        # Return the result array, which now contains the product of all elements except the current one for each index.
        return res