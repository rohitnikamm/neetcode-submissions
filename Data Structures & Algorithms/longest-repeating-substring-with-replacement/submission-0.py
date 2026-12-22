class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # Dictionary to store the frequency count of characters in the current window.
        count = {}
        
        # 'l' is the left pointer of the sliding window, starting at index 0.
        l = 0
        
        # 'maxf' keeps track of the count of the most frequent character in the current window.
        maxf = 0
        
        # The loop iterates through the string with 'r' being the right pointer.
        for r in range(len(s)):
            # Update the frequency count of the current character s[r] in the window.
            count[s[r]] = 1 + count.get(s[r], 0)
            
            # Update 'maxf' to the frequency of the most frequent character in the window.
            maxf = max(maxf, count[s[r]])

            # Check if the current window size exceeds the allowed number of replacements (k).
            # The formula (r - l + 1) is the size of the current window.
            # If the window size minus the frequency of the most frequent character is greater than k,
            # it means there are more characters than we can replace.
            if (r - l + 1) - maxf > k:
                # Reduce the count of the character at the left pointer (s[l]) since we're shrinking the window.
                count[s[l]] -= 1
                # Move the left pointer to the right to shrink the window.
                l += 1

        # The result is the size of the largest valid window, calculated as (r - l + 1).
        return (r - l + 1)
