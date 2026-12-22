class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #bucket sort using hashmap
        count = {} #hashmap containing values
        freq = [[] for i in range(len(nums) +  1)] #create empty lists (index/freq of element)

        for n in nums:
            count[n] = 1 + count.get(n, 0) #count 
        for n, c in count.items(): #return each key value pair
            freq[c].append(n)

        res = []
        for i in range(len(freq)-1, 0, -1):
            for num in freq[i]:
                res.append(num)
                if len(res) == k:
                    return res