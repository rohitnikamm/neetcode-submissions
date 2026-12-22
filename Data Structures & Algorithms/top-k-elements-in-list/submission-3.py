class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {} #values make a count
        freq = [[] for i in range(len(nums) + 1)] #count frequency of values

        for n in nums:
            count[n] = 1 + count.get(n, 0) #add 1 to the count of values
        for n, c in count.items():
            freq[c].append(n)

        res = []
        for i in range(len(freq)-1, 0 , -1):
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res
