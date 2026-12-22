class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #hashmap
        count = {} #values
        freq = [[] for i in range(len(nums) + 1)] #key (freq of value)
        
        for n in nums:
            count[n] = 1 + count.get(n, 0) #count freq of values in nums
        for n, c in count.items(): #items returns the key value pairs
            freq[c].append(n) #add count to freq array

        res = []
        for i in range(len(freq)-1, 0, -1):
             #start from end to beginning and go in decending order
            for n in freq[i]:
                res.append(n) #append most freq elements to res
                if len(res) == k: #ensure we have top k elements
                    return res