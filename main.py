'''
LRUcache class
need the set the capacity in construction 
- get(key): if the key doesn't exist in the cache, return 'None'
- put(key, value)

Once filled, the cache removes the least recently used item
'''
import time

class Node:
    def __init__(self, key, value, expire_time):
        self.value = value
        self.key = key
        self.expire_time = expire_time
        
        self.next = None
        self.prev = None

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {} # hash-type for fast lookup
        
        # dummy head and tail
        self.head = Node(0, 0, 0)
        self.tail = Node(0, 0, 0)
        
        self.head.next = self.tail
        self.tail.prev = self.head
    
    def _remove(self, node):
        prv = node.prev
        nxt = node.next
        prv.next = nxt 
        nxt.prev = prv
    
    def _add_to_head(self, node):
        node.next = self.head.next
        node.prev = self.head
        self.head.next.prev = node
        self.head.next = node 
        
    
    def get(self, key):
        # if key doesn't exist in cache
        if key not in self.cache:
            return None
        
        node = self.cache[key]
        if node.expire_time < time.time():
            self._remove(node)
            del self.cache[key]
            return None
        
        # move to most recent
        self._remove(node)
        self._add_to_head(node)
        return node.value
        
    def put(self, key, value):
        if key in self.cache: # if already exists in cache
            node = self.cache[key]
            node.value = value
            
            self._remove(node)
            self._add_to_head(node)
        else:
            expire_time = time.time() + 2
            node = Node(key, value, expire_time)
            self.cache[key] = node
            self._add_to_head(node)
            
            if len(self.cache) > self.capacity: # if the cache size is larger than capacity
                lru = self.tail.prev
                self._remove(lru) # remove from the double linked list
                del self.cache[lru.key] # remove from the hash
                
def main():
    cache = LRUCache(2)
    
    cache.put(1, 'A')
    cache.put(2, 'B')
    
    print ("Get 1:", cache.get(1) ) 
    print ("Get 3:", cache.get(3) ) 
    
    cache.put(3, 'C') # should evit key 2
    print ("Get 2:", cache.get(2) ) 
    print ("Get 1:", cache.get(1) ) 
    
    time.sleep(3)
    print ("waiting...")
    print ("Get 1:", cache.get(1) ) 
main()