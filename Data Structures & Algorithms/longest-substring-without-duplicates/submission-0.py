class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # Initialize a set to store the unique characters of the current substring.
        # A set is used because it allows for O(1) lookups and removal.
        charSet = set()
        
        # 'l' is the left pointer of the sliding window, starting at index 0.
        l = 0
        
        # 'res' stores the length of the longest substring without repeating characters.
        res = 0

        # 'r' is the right pointer of the sliding window, which moves through each character in the string 's'.
        for r in range(len(s)):
            # If the character at 'r' is already in the set (i.e., a repeat character),
            # we shrink the window by removing characters from the left until there are no duplicates.
            while s[r] in charSet:
                # Remove the character at the left pointer from the set.
                charSet.remove(s[l])
                # Move the left pointer to the right, shrinking the window.
                l += 1
            
            # Add the current character (at index 'r') to the set.
            charSet.add(s[r])
            
            # Update 'res' with the maximum length of the substring found so far.
            # The length of the current substring is (r - l + 1).
            res = max(res, r - l + 1)
        
        # After the loop, return the length of the longest substring without repeating characters.
        return res
