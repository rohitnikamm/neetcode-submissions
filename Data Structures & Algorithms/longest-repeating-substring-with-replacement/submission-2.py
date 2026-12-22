class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        #1) Initialize counter hashmap, longest substring, and left pointer
        count = {}
        res = 0
        l = 0
        maxf = 0

        #2) Increment count of char at right pointer or default value of 0
        for r in range(len(s)):
            count[s[r]] = 1 + count.get(s[r], 0)
            maxf = max(maxf, count[s[r]])

            #3) Subtract length of window by most frequent character to determine if the window is valid
            while (r - l + 1) - maxf > k:
                #4) If so, slide window up and decrement count of char at left pos
                count[s[l]] -= 1
                l += 1

            #5) Update result
            res = max(res, r - l + 1)
        return res