class Node: 
    def __init__(self, key, value):
        self.key, self.val = key, value
        self.prev = None
        self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        # hash map to map a key to node 
        # doubly linked list to traverse (oldest/lru on left, newest/mru on right)

        self.cap = capacity 
        self.mappings = {}
        
        self.left = Node(0,0) #lru sentinel node for lru
        self.right = Node(0,0) #mru sentinel node for mru
        self.left.next = self.right #doubly linked list 
        self.right.prev = self.left #doubly linked list

    #introduce remove and insert helper functions 
    def remove(self, node): 
        prv, nxt = node.prev, node.next 
        prv.next = nxt
        nxt.prev = prv

    def insert(self, node):
        prv = self.right.prev
        nxt = self.right

        prv.next = node
        nxt.prev = node 
        node.prev = prv 
        node.next = nxt

    def get(self, key: int) -> int:
        if key in self.mappings: 
            self.remove(self.mappings[key])
            self.insert(self.mappings[key])
            return self.mappings[key].val
        else:
            return -1

    def put(self, key: int, value: int) -> None:
        if key in self.mappings: 
            self.remove(self.mappings[key]) #remove old node
        self.mappings[key] = Node(key, value)
        self.insert(self.mappings[key])

        # check if the capacity goes over, if it does evict lru, the leftmost node
        if len(self.mappings) > self.cap: 
            lru = self.left.next
            self.remove(lru)
            del self.mappings[lru.key]
