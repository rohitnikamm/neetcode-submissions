class TimeMap:

    def __init__(self):
        # 1) Create hashmap
        self.store = {} # key=string, value=[list of [value, timestamp]]

    def set(self, key: str, value: str, timestamp: int) -> None:
        # 2) Create hashmap for key if it doesnt exist alr
        if key not in self.store:
            self.store[key] = []
        # 3) Append value and timestamp to key
        self.store[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        res = ''
        values = self.store.get(key, []) #find match for key otherwise return []

        # 4) Binary search
        l, r = 0, len(values) - 1
        
        while l <= r:
            m = (l + r) // 2

            # 5) Check if timestamp exists in hashmap
            if values[m][1] <= timestamp:
                # Set result to the curr value and update left pointer to look for larger val
                res = values[m][0] #value of the m-th entry
                l = m + 1

            else: # if timstamp in values > timestamp expected than its invalid and we need to look for smaller values
                r = m - 1

        return res