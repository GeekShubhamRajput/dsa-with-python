## HT: LRU Cache

# Write remove_node, add_to_end, get and put for LRUCache.
# It's a cache with a size limit. When it's full, adding a new key removes 
# the key that was used longest ago (least recently used, or LRU).

class Node:
  def __init__(self, key, value):
    self.key = key
    self.value = value
    self.next = None
    self.prev = None

class LRUCache:
  def __init__(self, capacity):
    self.capacity = capacity
    self.cache = {}
    self.head = Node(None, None)
    self.tail = Node(None, None)
    self.head.next = self.tail
    self.tail.prev = self.head

  def print_list(self):
    values = []
    temp = self.head.next

    while temp is not self.tail:
      values.append(f"{temp.key}:{temp.value}")
      temp = temp.next

    print(" <-> ".join(values) if values else "empty list")

  def remove_node(self, node):
    prev_node = node.prev
    next_node = node.next

    prev_node.next = next_node
    next_node.prev = prev_node

  def add_to_end(self, node):
    last_node = self.tail.prev
    last_node.next = node
    node.prev = last_node
    node.next = self.tail
    self.tail.prev = node

  def get(self, key):
    if key not in self.cache:
      return -1

    node = self.cache[key]
    self.remove_node(node)
    self.add_to_end(node)
    return node.value
  
  def put(self, key, value):
    if key in self.cache:
      node = self.cache[key]
      node.value = value
      self.remove_node(node)
      self.add_to_end(node)
    else:
      node = Node(key, value)
      self.cache[key] = node
      self.add_to_end(node)

    if len(self.cache) > self.capacity:
      lru_node = self.head.next
      self.remove_node(lru_node)
      del self.cache[lru_node.key]

cache = LRUCache(2)
cache.put(1, 10)
cache.put(2, 20)
print('get(1):', cache.get(1))
cache.print_list()

cache.put(3, 30)
print('get(2):', cache.get(2))

cache.put(4, 40)
print('get(1):', cache.get(1))
print('get(3):', cache.get(3))
print('get(4):', cache.get(4))
cache.print_list()
"""
  EXPECTED OUTPUT:
  ----------------
  get(1): 10
  2:20 <-> 1:10
  get(2): -1
  get(1): -1
  get(3): 30
  get(4): 40
  3:30 <-> 4:40
"""
