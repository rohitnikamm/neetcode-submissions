#1) Create class for each node containing hashmap within the node
class Node:
    def __init__(self, key, val):
        self.key, self.val = key, val
        self.prev = self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity # store capacity
        self.cache = {} # hashmap to map key to node
        
        # 2) Dummy node for LRU and MRU
        self.right, self.left = Node(0, 0), Node(0, 0)
        self.left.next, self.right.prev = self.right, self.left # left=LRU, right=MRU

    # remove node from list by moving left pointer to node.next node and right pointer to node.prev
    def remove(self, node):
        prev, nxt = node.prev, node.next # assign pointers
        prev.next, nxt.prev = nxt, prev # switch pointers

    # insert node at right
    def insert(self, node):
        prev, nxt = self.right.prev, self.right
        prev.next = nxt.prev = node # assign pointers to center node
        node.next, node.prev = nxt, prev # assign node pointers to nxt and prev

    def get(self, key: int) -> int:
        # If key exists return the val
        if key in self.cache:
            self.remove(self.cache[key])
            self.insert(self.cache[key])

            return self.cache[key].val
        return -1
        

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
        # create new node in hashmap
        self.cache[key] = Node(key, value)
        # insert node in list
        self.insert(self.cache[key])

        # Check capacity of cache
        if len(self.cache) > self.cap:
            # remove from list and delete LRU from hashmap
            lru = self.left.next
            self.remove(lru)
            del self.cache[lru.key]
        
