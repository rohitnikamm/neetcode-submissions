class Solution:
    def reverseString(self, s: List[str]) -> None:
       # one pointer in beginning and one at end, must swap places until reach middle if even number of chars, or one char away if odd.
        l = 0
        r = len(s)-1

        while l < r:
            temp = s[l]
            s[l] = s[r]
            s[r] = temp

            l += 1
            r -= 1
        
            print(s)
        