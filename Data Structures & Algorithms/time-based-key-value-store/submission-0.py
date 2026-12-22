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

        # Binary search
        l, r = 0, len(values) - 1
        
        while l <= r:
            m = (l + r) // 2

            # Check if timestamp exists in hashmap
            if values[m][1] <= timestamp:
                res = values[m][0] #value of the m-th entry
                l = m + 1

            else: # if timstamp in values > timestamp expected than its invalid
                r = m - 1

        return res