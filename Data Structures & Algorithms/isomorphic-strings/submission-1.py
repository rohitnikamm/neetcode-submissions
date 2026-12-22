class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        # ensure both same length
        if len(s) != len(t):
            return False

        # make a char map of s to t
        # iterate through s and create a map of the char location of s with t and expect it as you iterate?
        hashmap = {}

        for i, c in enumerate(s):
            # if c exists in hashmap and is not equal to its mapped value return False
            # NOTE: compare char mappings not the char values since the char values will never be equal
            if c in hashmap:
                if (hashmap[c] != t[i]):
                    return False

            # if it doesnt exist add it
            else:
                # no duplicate mappings
                if t[i] in hashmap.values():
                    return False

                hashmap[c] = t[i] # char s - key; char t - val

        return True