class Solution:
    def isPalindrome(self, s: str) -> bool:
        #1) init pointers
        l = 0
        r = len(s) - 1

        while l < r:

            #3) if not alphaNum, move pointers
            while l < r and not self.alphaNum(s[l]):
                l += 1
            while r > l and not self.alphaNum(s[r]):
                r -= 1

            #4) if chars no match, return False
            if s[l].lower() != s[r].lower():
                return False

            #5) if match, move pointers
            l += 1
            r -= 1
        return True

    #2) ensure character is alphanumeric (returns True/False)
    def alphaNum(self, c):
        return (
            ord('A') <= ord(c) <= ord('Z') or
            ord('a') <= ord(c) <= ord('z') or
            ord('0') <= ord(c) <= ord('9')
        )