class Solution:
    def isPalindrome(self, s: str) -> bool:
        # ensure char is alphanumeric. then place a pointer at either end of the string. check if chars are same, if they are increment pointers. if met with a space char then increment pointer until not at a space. if not return false.

        # convert string to lowercase chars
        s = s.lower()

        l = 0
        r = len(s) - 1

        # loop through string
        while l < r:
            # move to a valid char
            while (s[l].isalnum() == False) and l < r:
                l += 1
            while (s[r].isalnum() == False) and l < r:
                r -= 1

            # check char
            if s[l] != s[r]:
                    return False

            # increment/decrement
            l += 1
            r -= 1

        return True
