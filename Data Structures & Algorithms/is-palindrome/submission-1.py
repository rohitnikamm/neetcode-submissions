class Solution:
    def isPalindrome(self, s: str) -> bool:
        l, r = 0, len(s)-1 #init 2 pointers
        
        while l < r: #while they have not met
            #move left pointer to the right if char is alphanumeric
            while l < r and not self.alphaNum(s[l]):
                l += 1
            #move right pointer to the left if char is alphanumeric
            while r > l and not self.alphaNum(s[r]):
                r -= 1
            #if char on left is not equal to char on right return False
            if s[l].lower() != s[r].lower():
                return False
            l, r = l + 1, r - 1 #move pointers inward if char did not qualify in above while statements
        return True #if entire string is checked and no mismatch is found, return True (it is a palindrome)


    def alphaNum(self, c): #ensure character is alphanumeric
        #return true if char is uppercase letter, lowercase letter, or digit
        return (
            ord('A') <= ord(c) <= ord('Z') or
            ord('a') <= ord(c) <= ord('z') or
            ord('0') <= ord(c) <= ord('9')
        )